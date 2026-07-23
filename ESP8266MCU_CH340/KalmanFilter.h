#ifndef KALMAN_FILTER_H
#define KALMAN_FILTER_H

/**
 * @file KalmanFilter.h
 * @brief Thuật toán Lọc Nhiễu Kalman Filter 1D dành riêng cho Cảm Biến Độ Ẩm & Nhiệt Độ Nhà Nấm
 * @details Giúp khử nhiễu tín hiệu do hơi nước phun sương đọng trực tiếp lên đầu đo cảm biến DHT22/AM2302.
 */

class KalmanFilter {
private:
    float _err_measure; // Độ lệch chuẩn của phép đo (Measurement Uncertainty)
    float _err_estimate; // Độ lệch chuẩn của ước lượng (Estimation Uncertainty)
    float _q;            // Nhiễu quá trình (Process Noise Variance)
    
    float _current_estimate; // Giá trị ước lượng hiện tại
    float _last_estimate;    // Giá trị ước lượng trước đó
    float _kalman_gain;      // Hệ số Kalman (Kalman Gain)

public:
    /**
     * @brief Khởi tạo bộ lọc Kalman Filter 1D
     * @param me_e Độ nhiễu của cảm biến (Mặc định: 2.0)
     * @param est_e Độ không chắc chắn ban đầu (Mặc định: 2.0)
     * @param q Nhiễu biến đổi của môi trường (Mặc định: 0.01)
     */
    KalmanFilter(float me_e = 2.0, float est_e = 2.0, float q = 0.01) {
        _err_measure = me_e;
        _err_estimate = est_e;
        _q = q;
        _current_estimate = 0;
        _last_estimate = 0;
        _kalman_gain = 0;
    }

    /**
     * @brief Lọc và trả về giá trị mịn sau khi loại bỏ nhiễu
     * @param mea Giá trị đo thô từ cảm biến
     * @return float Giá trị đã qua lọc Kalman
     */
    float updateEstimate(float mea) {
        _kalman_gain = _err_estimate / (_err_estimate + _err_measure);
        _current_estimate = _last_estimate + _kalman_gain * (mea - _last_estimate);
        _err_estimate =  (1.0 - _kalman_gain) * _err_estimate + fabs(_last_estimate - _current_estimate) * _q;
        _last_estimate = _current_estimate;

        return _current_estimate;
    }

    void setParameters(float me_e, float est_e, float q) {
        _err_measure = me_e;
        _err_estimate = est_e;
        _q = q;
    }
};

#endif // KALMAN_FILTER_H
