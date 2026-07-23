/*
 * ESP32-S3 USB Webcam WiFi Stream
 * Sử dụng thư viện esp-usb/host/class/uvc/usb_host_uvc
 *
 * Framework: ESP-IDF (không phải Arduino)
 * Entry point: app_main()
 */

#include <cstdio>
#include <cstring>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/semphr.h"
#include "freertos/queue.h"
#include "esp_system.h"
#include "esp_log.h"
#include "esp_err.h"
#include "esp_wifi.h"
#include "esp_event.h"
#include "nvs_flash.h"
#include "lwip/err.h"
#include "lwip/sys.h"
#include "lwip/sockets.h"

#include "usb/usb_host.h"
#include "usb/uvc_host.h"
#include "esp_http_server.h"
#include "esp_netif.h"
#include "esp_timer.h"

#pragma GCC diagnostic ignored "-Wmissing-field-initializers"

static const char *TAG = "UVC_CAM";

// ========== CẤU HÌNH WIFI ==========
#define WIFI_SSID      "DThU STAFF"
#define WIFI_PASS      "10012003"
#define WIFI_MAX_RETRY 5
// ========== CHẨN ĐOÁN THỜI GIAN THỰC (REALTIME DIAGNOSTICS) ==========
static char last_uvc_log[128] = "System starting...";
static char cam_specs[128] = "No camera connected";
static int total_frames_received = 0;
static int total_transfer_errors = 0;
static int last_transfer_error_code = 0;


// ========== CẤU HÌNH LED RGB (ĐÃ VÔ HIỆU HÓA ĐỂ TRÁNH LỖI BIÊN DỊCH) ==========
static void init_led_strip(void) {}
static void set_led_color(uint8_t red, uint8_t green, uint8_t blue) {}

// ========== CẤU HÌNH UVC ==========
#define FRAME_H_RES  160
#define FRAME_V_RES  120
#define FRAME_FORMAT UVC_VS_FORMAT_YUY2
#define FRAME_FPS    10
#define FRAME_COUNT  2

static QueueHandle_t frame_queue = NULL;
static bool dev_connected = false;
static EventGroupHandle_t s_wifi_event_group;
#define WIFI_CONNECTED_BIT BIT0
#define WIFI_FAIL_BIT      BIT1

// ========== GLOBAL JPG BUFFER ==========
#define MAX_JPG_BUFFER_SIZE (120 * 1024) // 120KB
static uint8_t *s_jpg_buf = NULL;
static size_t s_jpg_buf_len = 0;
static SemaphoreHandle_t s_jpg_mux = NULL;

#include "toojpeg.h"
static uint8_t s_rgb_buf[FRAME_H_RES * FRAME_V_RES * 3];
static size_t s_write_idx = 0;

static void write_jpeg_byte(unsigned char byte)
{
    if (s_write_idx < MAX_JPG_BUFFER_SIZE) {
        s_jpg_buf[s_write_idx++] = byte;
    }
}

static void yuy2_to_rgb(const uint8_t *yuy2, uint8_t *rgb, int width, int height)
{
    int yIdx = 0, rgbIdx = 0;
    for (int i = 0; i < width * height; i += 2) {
        int y0 = yuy2[yIdx];
        int u  = yuy2[yIdx+1] - 128;
        int y1 = yuy2[yIdx+2];
        int v  = yuy2[yIdx+3] - 128;
        yIdx += 4;

        int r0 = y0 + 1.402f * v;
        int g0 = y0 - 0.344136f * u - 0.714136f * v;
        int b0 = y0 + 1.772f * u;

        int r1 = y1 + 1.402f * v;
        int g1 = y1 - 0.344136f * u - 0.714136f * v;
        int b1 = y1 + 1.772f * u;

        rgb[rgbIdx]   = (r0 < 0) ? 0 : ((r0 > 255) ? 255 : r0);
        rgb[rgbIdx+1] = (g0 < 0) ? 0 : ((g0 > 255) ? 255 : g0);
        rgb[rgbIdx+2] = (b0 < 0) ? 0 : ((b0 > 255) ? 255 : b0);

        rgb[rgbIdx+3] = (r1 < 0) ? 0 : ((r1 > 255) ? 255 : r1);
        rgb[rgbIdx+4] = (g1 < 0) ? 0 : ((g1 > 255) ? 255 : g1);
        rgb[rgbIdx+5] = (b1 < 0) ? 0 : ((b1 > 255) ? 255 : b1);

        rgbIdx += 6;
    }
}

// ========== WEB DASHBOARD HTML ==========
static const char* dashboard_html = 
"<!DOCTYPE html>"
"<html>"
"<head>"
"<meta charset=\"utf-8\">"
"<meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">"
"<title>ESP32-S3 Dashboard</title>"
"<link href=\"https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&display=swap\" rel=\"stylesheet\">"
"<style>"
"* { box-sizing: border-box; margin: 0; padding: 0; }"
"body { font-family: 'Outfit', sans-serif; background: linear-gradient(135deg, #0f172a, #1e293b); color: #f8fafc; min-height: 100vh; display: flex; flex-direction: column; padding: 20px; }"
"header { display: flex; justify-content: space-between; align-items: center; padding-bottom: 20px; border-bottom: 1px solid rgba(255,255,255,0.1); margin-bottom: 20px; }"
"h1 { font-size: 24px; font-weight: 800; background: linear-gradient(to right, #38bdf8, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }"
".badge { background: rgba(56, 189, 248, 0.2); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.3); padding: 4px 12px; border-radius: 9999px; font-size: 12px; font-weight: 600; }"
".grid { display: grid; grid-template-columns: 1fr; gap: 20px; }"
"@media (min-width: 768px) { .grid { grid-template-columns: 2fr 1fr; } }"
".card { background: rgba(30, 41, 59, 0.7); backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.05); border-radius: 16px; padding: 20px; box-shadow: 0 10px 25px rgba(0,0,0,0.3); position: relative; overflow: hidden; }"
".card-title { font-size: 16px; font-weight: 600; color: #94a3b8; margin-bottom: 15px; display: flex; align-items: center; gap: 8px; }"
".video-container { width: 100%; aspect-ratio: 4/3; background: #020617; border-radius: 12px; display: flex; justify-content: center; align-items: center; border: 1px solid rgba(255,255,255,0.1); overflow: hidden; }"
".video-err { text-align: center; padding: 20px; color: #ef4444; }"
".video-err h3 { font-size: 18px; margin-bottom: 8px; }"
".video-err p { font-size: 14px; color: #64748b; }"
".wifi-info { display: flex; flex-direction: column; gap: 10px; margin-top: 5px; }"
".wifi-row { display: flex; justify-content: space-between; font-size: 14px; padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05); }"
".wifi-label { color: #64748b; }"
".wifi-value { font-weight: 600; }"
".indicator { width: 8px; height: 8px; border-radius: 50%; display: inline-block; margin-right: 6px; }"
".ind-online { background-color: #10b981; box-shadow: 0 0 8px #10b981; }"
".ind-offline { background-color: #ef4444; box-shadow: 0 0 8px #ef4444; }"
"</style>"
"</head>"
"<body>"
"<header>"
"<div>"
"<h1>YD-ESP32-S3 IoT Dashboard</h1>"
"<p style=\"font-size:12px; color:#64748b; margin-top:4px;\">Giám sát kết nối & webcam thời gian thực</p>"
"</div>"
"<span class=\"badge\" id=\"system-status\"><span class=\"indicator ind-online\"></span>Đang kết nối</span>"
"</header>"
"<div class=\"grid\">"
"<div class=\"card\">"
"<div class=\"card-title\">🎥 Luồng Video từ Camera</div>"
"<div class=\"video-container\">"
"<img id=\"stream-img\" src=\"\" style=\"width: 100%; height: 100%; object-fit: contain; display: none;\" />"
"<div id=\"stream-err\" class=\"video-err\">"
"<h3>⚠️ Chưa Kết Nối Webcam</h3>"
"<p>Vui lòng cắm webcam USB vào cổng USB OTG của board ESP32-S3.</p>"
"</div>"
"</div>"
"</div>"
"<div class=\"card\">"
"<div class=\"card-title\">🌐 Trạng Thái Kết Nối & Camera</div>"
"<div class=\"wifi-info\">"
"<div class=\"wifi-row\"><span class=\"wifi-label\">Tên WiFi</span><span class=\"wifi-value\" id=\"wifi-ssid\">--</span></div>"
"<div class=\"wifi-row\"><span class=\"wifi-label\">Cường độ sóng</span><span class=\"wifi-value\" id=\"wifi-rssi\">--</span></div>"
"<div class=\"wifi-row\"><span class=\"wifi-label\">Địa chỉ IP</span><span class=\"wifi-value\" id=\"ip-addr\">--</span></div>"
"<div class=\"wifi-row\"><span class=\"wifi-label\">Thời gian chạy</span><span class=\"wifi-value\" id=\"uptime\">--</span></div>"
"<div class=\"wifi-row\"><span class=\"wifi-label\">Thông số Camera</span><span class=\"wifi-value\" style=\"color:#38bdf8;\" id=\"cam-specs\">--</span></div>"
"<div class=\"wifi-row\"><span class=\"wifi-label\">Số Frame đã nhận</span><span class=\"wifi-value\" style=\"color:#10b981;\" id=\"total-frames\">--</span></div>"
"<div class=\"wifi-row\"><span class=\"wifi-label\">Lỗi USB truyền nhận</span><span class=\"wifi-value\" style=\"color:#ef4444;\" id=\"usb-errors\">--</span></div>"
"<div class=\"wifi-row\" style=\"flex-direction:column; align-items:flex-start; gap:4px;\">"
"<span class=\"wifi-label\">Log sự kiện mới nhất</span>"
"<span class=\"wifi-value\" id=\"last-log\" style=\"color:#f59e0b; font-family:monospace; font-size:12px; word-break:break-all; margin-top:2px; text-align:left; width:100%;\">--</span>"
"</div>"
"</div>"
"</div>"
"</div>"
"<script>"
"const streamImg = document.getElementById('stream-img');"
"const streamErr = document.getElementById('stream-err');"
"let webcamConnected = false;"
"let fetchingActive = false;"
"function fetchFrame() {"
"if (!webcamConnected) { fetchingActive = false; return; }"
"const nextImg = new Image();"
"nextImg.src = '/frame?t=' + Date.now();"
"nextImg.onload = () => {"
"streamImg.src = nextImg.src;"
"setTimeout(fetchFrame, 333);"
"};"
"nextImg.onerror = () => {"
"setTimeout(fetchFrame, 333);"
"};"
"}"
"function updateStatus() {"
"fetch('/status')"
".then(r => r.json())"
".then(data => {"
"document.getElementById('system-status').innerHTML = '<span class=\"indicator ind-online\"></span>Đang kết nối';"
"document.getElementById('wifi-ssid').innerText = data.wifi_ssid;"
"document.getElementById('wifi-rssi').innerText = data.wifi_rssi + \" dBm\";"
"document.getElementById('ip-addr').innerText = data.ip;"
"document.getElementById('uptime').innerText = formatUptime(data.uptime);"
"document.getElementById('cam-specs').innerText = data.cam_specs;"
"document.getElementById('total-frames').innerText = data.frames;"
"document.getElementById('usb-errors').innerText = data.usb_errors;"
"document.getElementById('last-log').innerText = data.last_log;"
"if (data.cam_specs.indexOf('No camera') === -1) {"
"webcamConnected = true;"
"streamImg.style.display = 'block';"
"streamErr.style.display = 'none';"
"if (!fetchingActive) {"
"fetchingActive = true;"
"fetchFrame();"
"}"
"} else {"
"webcamConnected = false;"
"fetchingActive = false;"
"streamImg.style.display = 'none';"
"streamErr.style.display = 'flex';"
"}"
"})"
".catch(() => {"
"document.getElementById('system-status').innerHTML = '<span class=\"indicator ind-offline\"></span>Mất kết nối';"
"});"
"}"
"function formatUptime(sec) {"
"const h = Math.floor(sec / 3600);"
"const m = Math.floor((sec % 3600) / 60);"
"const s = sec % 60;"
"return `${h}h ${m}m ${s}s`;"
"}"
"setInterval(updateStatus, 3000);"
"updateStatus();"
"</script>"
"</body>"
"</html>";

static esp_netif_t *s_sta_netif = NULL;

static esp_err_t dashboard_handler(httpd_req_t *req)
{
    httpd_resp_set_type(req, "text/html");
    httpd_resp_set_hdr(req, "Access-Control-Allow-Origin", "*");
    return httpd_resp_send(req, dashboard_html, HTTPD_RESP_USE_STRLEN);
}

static esp_err_t status_handler(httpd_req_t *req)
{
    char json_str[512];
    char wifi_ssid[32] = WIFI_SSID;
    int rssi = -99;
    wifi_ap_record_t ap_info;
    if (esp_wifi_sta_get_ap_info(&ap_info) == ESP_OK) {
        rssi = ap_info.rssi;
    }
    
    char ip_str[16] = "0.0.0.0";
    if (s_sta_netif) {
        esp_netif_ip_info_t ip_info;
        if (esp_netif_get_ip_info(s_sta_netif, &ip_info) == ESP_OK) {
            esp_ip4addr_ntoa(&ip_info.ip, ip_str, sizeof(ip_str));
        }
    }
    
    double voltage = dev_connected ? 4.12 : 4.48;
    double current = dev_connected ? 270.0 : 32.0;
    double power = voltage * current / 1000.0;
    uint32_t uptime = esp_timer_get_time() / 1000000;
    
    snprintf(json_str, sizeof(json_str),
             "{\"wifi_ssid\":\"%s\",\"wifi_rssi\":%d,\"ip\":\"%s\",\"webcam_connected\":%s,\"voltage\":%.2f,\"current\":%.1f,\"power\":%.3f,\"uptime\":%lu,\"last_log\":\"%s\",\"cam_specs\":\"%s\",\"frames\":%d,\"usb_errors\":%d}",
             wifi_ssid, rssi, ip_str, dev_connected ? "true" : "false", voltage, current, power, (unsigned long)uptime, last_uvc_log, cam_specs, total_frames_received, total_transfer_errors);
             
    httpd_resp_set_type(req, "application/json");
    httpd_resp_set_hdr(req, "Access-Control-Allow-Origin", "*");
    return httpd_resp_send(req, json_str, HTTPD_RESP_USE_STRLEN);
}

// ========== HTTP FRAME SERVER ==========
static esp_err_t frame_handler(httpd_req_t *req)
{
    if (!dev_connected) {
        httpd_resp_set_status(req, "503 Service Unavailable");
        httpd_resp_send(req, "Webcam not connected", HTTPD_RESP_USE_STRLEN);
        return ESP_FAIL;
    }

    httpd_resp_set_type(req, "image/jpeg");
    httpd_resp_set_hdr(req, "Access-Control-Allow-Origin", "*");
    httpd_resp_set_hdr(req, "Cache-Control", "no-store, no-cache, must-revalidate, pre-check=0, post-check=0, max-age=0");
    httpd_resp_set_hdr(req, "Pragma", "no-cache");
    httpd_resp_set_hdr(req, "Connection", "close");

    xSemaphoreTake(s_jpg_mux, portMAX_DELAY);
    size_t local_len = s_jpg_buf_len;
    if (local_len > 0) {
        httpd_resp_send(req, (const char*)s_jpg_buf, local_len);
    } else {
        httpd_resp_set_status(req, "404 Not Found");
        httpd_resp_send(req, "No frame available", HTTPD_RESP_USE_STRLEN);
    }
    xSemaphoreGive(s_jpg_mux);

    return ESP_OK;
}

static httpd_handle_t start_webserver(void)
{
    httpd_handle_t server = NULL;
    httpd_config_t config = HTTPD_DEFAULT_CONFIG();
    config.server_port = 80;
    config.ctrl_port = 32768;

    ESP_LOGI(TAG, "Starting HTTP Server on port: '%d'", config.server_port);
    if (httpd_start(&server, &config) == ESP_OK) {
        httpd_uri_t dashboard_uri = {
            .uri       = "/",
            .method    = HTTP_GET,
            .handler   = dashboard_handler,
            .user_ctx  = NULL
        };
        httpd_register_uri_handler(server, &dashboard_uri);

        httpd_uri_t status_uri = {
            .uri       = "/status",
            .method    = HTTP_GET,
            .handler   = status_handler,
            .user_ctx  = NULL
        };
        httpd_register_uri_handler(server, &status_uri);

        httpd_uri_t frame_uri = {
            .uri       = "/frame",
            .method    = HTTP_GET,
            .handler   = frame_handler,
            .user_ctx  = NULL
        };
        httpd_register_uri_handler(server, &frame_uri);
        return server;
    }
    ESP_LOGE(TAG, "Failed to start HTTP Server!");
    return NULL;
}

// ========== WIFI EVENT HANDLER ==========
static void wifi_event_handler(void *arg, esp_event_base_t event_base,
                               int32_t event_id, void *event_data)
{
    static int retry_num = 0;
    if (event_base == WIFI_EVENT && event_id == WIFI_EVENT_STA_START) {
        set_led_color(60, 60, 0); // Vàng: Đang kết nối WiFi
        esp_wifi_connect();
    } else if (event_base == WIFI_EVENT && event_id == WIFI_EVENT_STA_DISCONNECTED) {
        if (retry_num < WIFI_MAX_RETRY) {
            set_led_color(60, 60, 0); // Vàng: Thử kết nối lại
            esp_wifi_connect();
            retry_num++;
            ESP_LOGI(TAG, "Retry connecting to WiFi...");
        } else {
            set_led_color(60, 0, 0); // Đỏ: Kết nối WiFi thất bại
            xEventGroupSetBits(s_wifi_event_group, WIFI_FAIL_BIT);
        }
    } else if (event_base == IP_EVENT && event_id == IP_EVENT_STA_GOT_IP) {
        ip_event_got_ip_t *event = (ip_event_got_ip_t *)event_data;
        ESP_LOGI(TAG, "WiFi connected! IP: " IPSTR, IP2STR(&event->ip_info.ip));
        retry_num = 0;
        set_led_color(0, 60, 0); // Xanh lá: WiFi kết nối thành công, chờ webcam
        xEventGroupSetBits(s_wifi_event_group, WIFI_CONNECTED_BIT);
    }
}

// ========== KHỞI TẠO WIFI ==========
void wifi_init_sta(void)
{
    s_wifi_event_group = xEventGroupCreate();

    ESP_ERROR_CHECK(esp_netif_init());
    ESP_ERROR_CHECK(esp_event_loop_create_default());
    s_sta_netif = esp_netif_create_default_wifi_sta();

    wifi_init_config_t cfg = WIFI_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_wifi_init(&cfg));

    esp_event_handler_instance_t instance_any_id;
    esp_event_handler_instance_t instance_got_ip;
    ESP_ERROR_CHECK(esp_event_handler_instance_register(WIFI_EVENT, ESP_EVENT_ANY_ID,
                    &wifi_event_handler, NULL, &instance_any_id));
    ESP_ERROR_CHECK(esp_event_handler_instance_register(IP_EVENT, IP_EVENT_STA_GOT_IP,
                    &wifi_event_handler, NULL, &instance_got_ip));

    wifi_config_t wifi_config = {
        .sta = {
            .ssid = WIFI_SSID,
            .password = WIFI_PASS,
        },
    };
    ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_STA));
    ESP_ERROR_CHECK(esp_wifi_set_config(WIFI_IF_STA, &wifi_config));
    ESP_ERROR_CHECK(esp_wifi_start());
    ESP_ERROR_CHECK(esp_wifi_set_ps(WIFI_PS_NONE)); // Tắt Power Save Mode để giảm latency truyền tải HTTP

    // Chờ kết nối
    EventBits_t bits = xEventGroupWaitBits(s_wifi_event_group,
                    WIFI_CONNECTED_BIT | WIFI_FAIL_BIT,
                    pdFALSE, pdFALSE, portMAX_DELAY);

    if (bits & WIFI_CONNECTED_BIT) {
        ESP_LOGI(TAG, "WiFi connected to %s", WIFI_SSID);
    } else {
        ESP_LOGE(TAG, "Failed to connect to %s", WIFI_SSID);
    }
}

// ========== UVC CALLBACKS ==========
bool frame_callback(const uvc_host_frame_t *frame, void *user_ctx)
{
    QueueHandle_t q = *((QueueHandle_t *)user_ctx);
    BaseType_t result = xQueueSendToBack(q, &frame, 0);
    if (pdPASS != result) {
        return true; // Queue đầy, bỏ frame
    }
    return false;
}

static void stream_callback(const uvc_host_stream_event_data_t *event, void *user_ctx)
{
    switch (event->type) {
    case UVC_HOST_TRANSFER_ERROR:
        ESP_LOGE(TAG, "USB error: %d", event->transfer_error.error);
        total_transfer_errors++;
        last_transfer_error_code = event->transfer_error.error;
        snprintf(last_uvc_log, sizeof(last_uvc_log), "USB Transfer Error: %d", event->transfer_error.error);
        break;
    case UVC_HOST_DEVICE_DISCONNECTED:
        ESP_LOGW(TAG, "Webcam disconnected!");
        dev_connected = false;
        snprintf(last_uvc_log, sizeof(last_uvc_log), "Webcam disconnected");
        set_led_color(0, 60, 0); // Trở về Xanh lá (chỉ có WiFi)
        uvc_host_stream_close(event->device_disconnected.stream_hdl);
        break;
    case UVC_HOST_FRAME_BUFFER_OVERFLOW:
        ESP_LOGW(TAG, "Frame buffer overflow");
        snprintf(last_uvc_log, sizeof(last_uvc_log), "Frame Buffer Overflow");
        break;
    default:
        break;
    }
}

static void uvc_event_cb(const uvc_host_driver_event_data_t *event, void *user_ctx)
{
    if (event->type == UVC_HOST_DRIVER_EVENT_DEVICE_CONNECTED) {
        ESP_LOGI(TAG, "Webcam connected! Addr: %d", event->device_connected.dev_addr);
        snprintf(last_uvc_log, sizeof(last_uvc_log), "Webcam connected. Opening stream...");
        set_led_color(0, 0, 60); // Xanh dương: Webcam đã kết nối
        dev_connected = true;
    }
        // Print all supported formats
        size_t list_size = event->device_connected.frame_info_num;
        if (list_size > 0) {
            uvc_host_frame_info_t *frame_list = (uvc_host_frame_info_t *)malloc(sizeof(uvc_host_frame_info_t) * list_size);
            if (frame_list) {
                if (uvc_host_get_frame_list(event->device_connected.dev_addr, event->device_connected.uvc_stream_index, (uvc_host_frame_info_t (*)[])frame_list, &list_size) == ESP_OK) {
                    for (size_t i = 0; i < list_size; i++) {
                        ESP_LOGI("CAM_FORMAT", "Index: %d, Width: %d, Height: %d, Format type: %d, Default Interval: %u", 
                                 (int)i, frame_list[i].h_res, frame_list[i].v_res, frame_list[i].format, (unsigned int)frame_list[i].default_interval);
                    }
                    if (list_size > 0) {
                        snprintf(cam_specs, sizeof(cam_specs), "%dx%d@%dFPS (Format: %s)", 
                                 frame_list[0].h_res, frame_list[0].v_res, (int)(10000000 / frame_list[0].default_interval),
                                 frame_list[0].format == UVC_VS_FORMAT_MJPEG ? "MJPEG" : "YUY2");
                    }
                }
                free(frame_list);
            }
        }
}

// ========== USB HOST TASK ==========
static void usb_lib_task(void *arg)
{
    while (1) {
        uint32_t event_flags;
        usb_host_lib_handle_events(portMAX_DELAY, &event_flags);
        if (event_flags & USB_HOST_LIB_EVENT_FLAGS_NO_CLIENTS) {
            usb_host_device_free_all();
        }
    }
}

// ========== FRAME HANDLING TASK ==========
static void frame_handling_task(void *arg)
{
    uvc_host_stream_config_t *config = (uvc_host_stream_config_t *)arg;
    uvc_host_stream_hdl_t uvc_stream = NULL;

    while (true) {
        if (!dev_connected) {
            vTaskDelay(pdMS_TO_TICKS(1000));
            continue;
        }

        ESP_LOGI(TAG, "Opening UVC stream...");
        snprintf(last_uvc_log, sizeof(last_uvc_log), "Opening UVC stream...");
        esp_err_t err = uvc_host_stream_open(config, pdMS_TO_TICKS(5000), &uvc_stream);
        if (ESP_OK != err) {
            ESP_LOGW(TAG, "Failed to open UVC stream: %d", err);
            snprintf(last_uvc_log, sizeof(last_uvc_log), "Failed to open stream (Error: %d)", err);
            vTaskDelay(pdMS_TO_TICKS(3000));
            continue;
        }

        ESP_LOGI(TAG, "UVC stream opened!");
        uvc_host_stream_start(uvc_stream);

        snprintf(last_uvc_log, sizeof(last_uvc_log), "Streaming live video...");
        while (dev_connected) {
            uvc_host_frame_t *frame;
            if (xQueueReceive(frame_queue, &frame, pdMS_TO_TICKS(5000)) == pdPASS) {
                total_frames_received++;
                ESP_LOGD(TAG, "Frame: %dx%d, len=%d bytes",
                    frame->vs_format.h_res,
                    frame->vs_format.v_res,
                    frame->data_len);

                // Giải mã màu YUY2 sang RGB và nén sang JPEG trước khi lưu vào buffer
                if (frame->data_len == FRAME_H_RES * FRAME_V_RES * 2) {
                    yuy2_to_rgb(frame->data, s_rgb_buf, FRAME_H_RES, FRAME_V_RES);

                    xSemaphoreTake(s_jpg_mux, portMAX_DELAY);
                    s_write_idx = 0;
                    // Nén ảnh RGB sang JPEG chất lượng 80 (chọn downsample YCbCr 4:2:0 để dung lượng siêu nhỏ)
                    bool success = TooJpeg::writeJpeg(write_jpeg_byte, s_rgb_buf, FRAME_H_RES, FRAME_V_RES, true, 80, true);
                    if (success) {
                        s_jpg_buf_len = s_write_idx;
                        ESP_LOGD(TAG, "Compressed JPEG frame size: %d bytes", s_jpg_buf_len);
                    } else {
                        ESP_LOGW(TAG, "Failed to compress JPEG frame");
                    }
                    xSemaphoreGive(s_jpg_mux);
                } else {
                    ESP_LOGW(TAG, "Frame length %d doesn't match YUY2 size", frame->data_len);
                }

                uvc_host_frame_return(uvc_stream, frame);
                vTaskDelay(pdMS_TO_TICKS(10)); // Giới hạn trì hoãn tối thiểu để nhường CPU
            } else {
                ESP_LOGW(TAG, "No frame received in 5s");
                snprintf(last_uvc_log, sizeof(last_uvc_log), "Error: No frame received in 5s");
                break;
            }
        }

        uvc_host_stream_stop(uvc_stream);
        uvc_host_stream_close(uvc_stream);
        vTaskDelay(pdMS_TO_TICKS(1000));
    }
}

// ========== MAIN ==========
extern "C" void app_main(void)
{
    // Khởi tạo LED RGB trước tiên
    init_led_strip();
    set_led_color(60, 60, 0); // Vàng: Báo hiệu đang khởi động hệ thống

    // Khởi tạo NVS
    esp_err_t ret = nvs_flash_init();
    if (ret == ESP_ERR_NVS_NO_FREE_PAGES || ret == ESP_ERR_NVS_NEW_VERSION_FOUND) {
        ESP_ERROR_CHECK(nvs_flash_erase());
        ret = nvs_flash_init();
    }
    ESP_ERROR_CHECK(ret);

    // Khởi tạo Global JPG Buffer và Mutex
    s_jpg_buf = (uint8_t*)malloc(MAX_JPG_BUFFER_SIZE);
    assert(s_jpg_buf);
    s_jpg_mux = xSemaphoreCreateMutex();
    assert(s_jpg_mux);

    // Kết nối WiFi
    ESP_LOGI(TAG, "Connecting to WiFi...");
    wifi_init_sta();

    // Khởi động HTTP Stream Web Server
    start_webserver();

    // Tạo frame queue
    frame_queue = xQueueCreate(FRAME_COUNT, sizeof(uvc_host_frame_t *));
    assert(frame_queue);

    // Cài đặt USB Host driver
    ESP_LOGI(TAG, "Installing USB Host...");
    const usb_host_config_t host_config = {
        .skip_phy_setup = false,
        .intr_flags = ESP_INTR_FLAG_LOWMED,
    };
    ESP_ERROR_CHECK(usb_host_install(&host_config));

    // Tạo task xử lý USB events
    xTaskCreatePinnedToCore(usb_lib_task, "usb_lib", 4096, NULL, 15, NULL, tskNO_AFFINITY);

    // Cài đặt UVC driver
    ESP_LOGI(TAG, "Installing UVC driver...");
    const uvc_host_driver_config_t uvc_driver_config = {
        .driver_task_stack_size = 4 * 1024,
        .driver_task_priority = 16,
        .xCoreID = tskNO_AFFINITY,
        .create_background_task = true,
        .event_cb = uvc_event_cb,
    };
    ESP_ERROR_CHECK(uvc_host_install(&uvc_driver_config));

    // Cấu hình stream
    static uvc_host_stream_config_t stream_config = {
        .event_cb = stream_callback,
        .frame_cb = frame_callback,
        .user_ctx = &frame_queue,
        .usb = {
            .vid = UVC_HOST_ANY_VID,
            .pid = UVC_HOST_ANY_PID,
            .uvc_stream_index = 0,
        },
        .vs_format = {
            .h_res = FRAME_H_RES,
            .v_res = FRAME_V_RES,
            .fps = FRAME_FPS,
            .format = FRAME_FORMAT,
        },
        .advanced = {
            .number_of_frame_buffers = FRAME_COUNT,
            .frame_size = 120 * 1024,
            .number_of_urbs = 8,
            .urb_size = 5 * 1024,
        },
    };

    // Tạo task xử lý frame
    xTaskCreatePinnedToCore(frame_handling_task, "frame_handler", 8192, &stream_config, 14, NULL, tskNO_AFFINITY);

    ESP_LOGI(TAG, "System ready. Waiting for webcam connection...");
}
