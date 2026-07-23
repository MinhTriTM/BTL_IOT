# BRIEFING — 2026-07-10T00:03:00+07:00

## Mission
Hoàn thiện toàn diện và chuẩn hóa học thuật cho tài liệu thuyết minh đề tài NCKH nấm Vân Chi đỏ.

## 🔒 My Identity
- Archetype: orchestrator
- Roles: orchestrator, user_liaison, human_reporter, successor
- Working directory: D:\IOT_NDNAM\.agents\orchestrator
- Original parent: top-level
- Original parent conversation ID: 7fbb044d-8ee1-4aba-b1bd-614549464edd

## 🔒 My Workflow
- **Pattern**: Project
- **Scope document**: D:\IOT_NDNAM\PROJECT.md
1. **Decompose**: Phân chia nhiệm vụ hoàn thiện thuyết minh thành các milestone dựa trên các chương mục của file Word và tích hợp tài liệu khoa học.
2. **Dispatch & Execute** (pick ONE):
   - **Delegate (sub-orchestrator)**: Phân rã nhiệm vụ lớn thành các sub-orchestrator cho từng milestone.
3. **On failure** (in this order):
   - Retry: nudge stuck agent or re-send task
   - Replace: spawn fresh agent with partial progress
   - Skip: proceed without (only if non-critical)
   - Redistribute: split stuck agent's remaining work
   - Redesign: re-partition decomposition
   - Escalate: report to parent (sub-orchestrators only, last resort)
4. **Succession**: Khi số lần spawn đạt 16, viết handoff.md, spawn successor và dừng.
- **Work items**:
  1. Khảo sát tài liệu gốc và Schoolar [pending]
  2. Lập kế hoạch chi tiết [pending]
  3. Thực hiện sửa đổi và tích hợp tài liệu [pending]
  4. Đánh giá chất lượng độc lập [pending]
- **Current phase**: 1
- **Current focus**: Khảo sát tài liệu gốc và Schoolar

## 🔒 Key Constraints
- Mọi tài liệu, code comment và giải thích nội bộ đều phải sử dụng TIẾNG VIỆT TUYỆT ĐỐI.
- Loại bỏ hoàn toàn vết tích liên quan đến "cà chua", "sốt cà chua", "tomato".
- Đảm bảo giữ nguyên cấu trúc bảng biểu, phông chữ Times New Roman 13 Pt, định dạng chuẩn học thuật.
- Trích dẫn theo chuẩn IEEE.
- Never reuse a subagent after it has delivered its handoff — always spawn fresh.

## Current Parent
- Conversation ID: 7fbb044d-8ee1-4aba-b1bd-614549464edd
- Updated: not yet

## Key Decisions Made
- Lựa chọn mô hình Project Pattern cho việc quản lý dự án.

## Team Roster
| Agent | Type | Work Item | Status | Conv ID |
|-------|------|-----------|--------|---------|
| Explorer 1 | teamwork_preview_explorer | Khảo sát file Word và tài liệu Schoolar | completed | 7ffa7ce2-64c6-4752-8ba0-5b9e8f22cd3f |
| Worker 1 | teamwork_preview_worker | Thiết kế script và thực hiện chỉnh sửa file Word | completed | 6635fe21-1972-4d3a-97fa-e8bd192ccbb7 |
| Reviewer 1 | teamwork_preview_reviewer | Đánh giá độc lập về định dạng và cấu trúc | completed | 565449e3-3558-4cdd-a3e7-1f5a95b12e50 |
| Reviewer 2 | teamwork_preview_reviewer | Đánh giá độc lập về định dạng và cấu trúc | completed | a205de75-a966-4718-bf19-9d500ade80c2 |
| Challenger 1 | teamwork_preview_challenger | Kiểm chứng thực nghiệm chất lượng và trích dẫn | completed | 0f4d65e0-95f6-4924-b160-daab81451b77 |
| Auditor 1 | teamwork_preview_auditor | Kiểm định forensic tính toàn vẹn và cheating | completed | 43bbedf8-8dec-42a8-a063-d57d76d9b3f4 |
| Worker 2 | teamwork_preview_worker | Sửa lỗi định dạng in nghiêng và trích dẫn | completed | 7acf3fe3-a200-4958-a404-b77752148cfb |
| Reviewer 3 | teamwork_preview_reviewer | Đánh giá độc lập về định dạng và cấu trúc V2 | completed | ee720ff5-f6bf-4441-b7c4-a0d0e87e98d9 |
| Reviewer 4 | teamwork_preview_reviewer | Đánh giá độc lập về logic học thuật V2 | completed | c4710792-5610-47e6-9eb6-10be2d3d9d7c |
| Challenger 2 | teamwork_preview_challenger | Kiểm chứng thực nghiệm chất lượng V2 | completed | de8f2294-fff0-49cb-876a-4a5639271fc1 |
| Auditor 2 | teamwork_preview_auditor | Kiểm định forensic tính toàn vẹn V2 | completed | a738dee6-1206-4b4d-ac31-31408c0a3953 |
| Worker 3 | teamwork_preview_worker | Sửa lỗi in nghiêng nấm trong tài liệu tham khảo | in-progress | 8e2767f7-0914-401a-a85f-7ac09a5f7e67 |

## Succession Status
- Succession required: no
- Spawn count: 12 / 16
- Pending subagents: 8e2767f7-0914-401a-a85f-7ac09a5f7e67
- Predecessor: none
- Successor: not yet spawned

## Active Timers
- Heartbeat cron: 7fbb044d-8ee1-4aba-b1bd-614549464edd/task-17
- Safety timer: none
- On succession: kill all timers before spawning successor
- On context truncation: run manage_task(Action="list") — re-create if missing

## Artifact Index
- D:\IOT_NDNAM\ORIGINAL_REQUEST.md — Yêu cầu gốc của dự án
- D:\IOT_NDNAM\.agents\orchestrator\progress.md — Tiến độ thực hiện của dự án
