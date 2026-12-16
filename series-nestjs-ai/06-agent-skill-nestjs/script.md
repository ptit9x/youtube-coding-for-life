# NestJS #06 — AGENTS.md và Skills: Dạy AI nhớ project

- **Series:** Học NestJS bằng AI — tập 6/19
- **Target runtime:** 8–9 phút (~830 từ thoại + khoảng nghỉ review/diff)
- **Outcome:** Viewer hiểu 2 tầng context cho AI coding agent: project rules (AGENTS.md), on-demand workflow (Skills). Áp dụng cho nestjs-base-with-ai NestJS project.
- **Pain mở EP07:** Access token hết hạn, user phải đăng nhập lại. Chưa có refresh token.

---

## PART 1 — SCRIPT

> **Ghi chú prompt:** Các prompt được xen kẽ đúng vị trí trong kịch bản.
> Host paste từng prompt vào agent panel Antigravity, review kết quả, rồi mới chuyển sang prompt tiếp theo.

Mỗi conversation mới, AI lại là một dev mới vào công ty bạn. Giỏi — nhưng không nhớ gì. Bạn phải giải thích lại từ đầu: file nào nằm đâu, quy tắc nào cấm, workflow chạy thứ tự nào.

Lần một thì chịu được. Lần thứ mười thì không. Codebase càng lớn, hóa đơn giải thích lại càng đắt.

Và nghịch lý nằm ở đây: AI đọc được code rất tốt. Nhưng convention không nằm trong source code — nó nằm trong đầu bạn.

Nên mình làm một vòng trực tiếp: cho agent đọc toàn bộ codebase, tự rút ra convention chung. Mình duyệt. Đúng thì ghi thành rule cho mọi conversation sau.

> ---
>
> ### 🎬 PROMPT 1 — Audit convention từ code đã hoàn thiện
>
> **Mục đích:** Mở video. Cho AI đọc toàn bộ code — rút ra convention
> chung giữa các feature đã stable. Trong lúc agent quét, host thoại
> phần concept hai tầng (narrate over fast-forward).
>
> **Conversation:** Conversation đầu tiên. AGENTS.md chưa tồn tại.
>
> ```text
> Read all code base.
>
> List the SHARED conventions that BOTH features follow — file layout,
> dependency direction, database workflow, verification steps.
>
> Exclude feature-specific rules (password hashing, JWT logic). Those are
> business rules, not architecture templates.
>
> Output as bullet list grouped by category. Max 2 sentences per item.
> ```
>
> ---

Trong lúc agent quét code, mình nói nhanh kiến trúc đích.

Vấn đề không phải AI đọc kém. Convention đang nằm sai chỗ — trong đầu người, không trong repo.

Cách sửa có hai tầng. AGENTS.md giữ rule luôn cần. Skill giữ workflow theo nhu cầu.

Bắt đầu với AGENTS.md. Đây là định dạng mở dành cho coding agent. Hơn sáu mươi nghìn repo mã nguồn mở đã dùng.

Agentic AI Foundation thuộc Linux Foundation đang quản lý định dạng này. Antigravity, Codex, Cơ-xờ và nhiều agent khác đều hỗ trợ.

Nhưng hỗ trợ không có nghĩa mọi tool nạp giống nhau. Tập này mình kiểm chứng trên đúng công cụ đang dùng: Antigravity.

Kiến trúc chi tiết thì dài. Nếu nhét hết vào rule, context bị tốn cho những thứ chưa cần.

Nên mình để docs architecture và database schema ra file riêng. AGENTS.md ghi rõ lúc nào agent phải đọc từng file.

Khi đổi boundary module, đọc architecture. Khi đổi model, đọc database schema. Một đường dẫn không có điều kiện chỉ là biển chỉ đường mơ hồ.

Mình gọi AGENTS.md là Hot Memory. Docs là Cold Memory. Đây là cách gọi trong project này, không phải thuật ngữ của chuẩn.

Lúc này project nhỏ nên agent đọc trọn được như vừa rồi. Nhưng repo lớn dần, vài trăm file, context window không chứa nổi. Lúc đó đổ hết code vào prompt là cách chắc chắn thất bại.

AGENTS.md không chứa chi tiết. Nó chỉ đường. Agent chỉ nạp đúng thứ cần cho task hiện tại.

Context window có giới hạn. Cách dùng nó mới quan trọng hơn kích thước của nó.

Agent đọc xong. Nó gom được convention chung giữa hai feature.

Nó muốn đưa rule hash password vào danh sách convention. Mình từ chối. Đó là business rule của Auth, không phải kiến trúc chung.

Đây là bước review bằng mắt. AI đề xuất. Người hiểu project quyết định.

Sau khi duyệt plan, mình cho agent tạo AGENTS.md, docs và nest-feature Skill.

> ---
>
> ### 🎬 PROMPT 2 — Tạo AGENTS.md + docs/ + Skill từ convention đã duyệt
>
> **Mục đích:** Sau khi host review output prompt 1 và loại bỏ business rule
> (ví dụ: hash password), prompt này yêu cầu AI tạo toàn bộ convention files
> trong 1 lần: AGENTS.md (Hot Memory), docs/ (Cold Memory) và nest-feature Skill.
>
> **Conversation:** Cùng conversation với Prompt 1.
>
> ```text
> Based on the shared conventions I just approved, read the current project
> structure and create these 5 files:
>
> 1. `AGENTS.md` (repo root) — Hot Memory, always loaded.
>    Project overview, directory layout, dependency rules, database
>    conventions (Prisma 8, banned Prisma 7 patterns), conditional reading
>    rules for docs/, env/config, testing commands, agent workflow.
>    Target under 150 lines.
>
> 2. `docs/architecture.md` — Cold Memory, read when changing module
>    boundaries. Detailed src/ tree, dependency diagram, responsibility
>    table per layer (what each DOES and what is FORBIDDEN), module
>    dependency map. Based on actual code only.
>
> 3. `docs/database-schema.md` — Cold Memory, read when changing models.
>    Current models from contract.prisma, migration workflow with concrete
>    commands, patterns in use, banned Prisma 7 patterns with WRONG vs
>    CORRECT examples. Based on actual code only.
>
> 4. `.agents/skills/nest-feature/SKILL.md` — Skill for scaffolding NestJS
>    business features.
>    Frontmatter: name `nest-feature`, description as router (when to use,
>    when NOT to use).
>    Instructions as numbered rules: read references first, present plan
>    before coding, thin controllers, explicit business rules per feature,
>    no generic CRUD, repository contracts without Prisma imports, Prisma 8
>    only (ban @prisma/client, PrismaClient, schema.prisma, migrate dev),
>    verification after every change.
>
> 5. `.agents/skills/nest-feature/references/architecture.md` — Reference
>    loaded on demand. Directory tree, dependency diagram, layer explanation.
> ```
>
> ---

Antigravity dùng progressive disclosure. Ban đầu, agent chỉ thấy tên và description của Skill.

Khi task phù hợp, agent mới đọc toàn bộ instruction. Context không phải gánh mọi workflow trong mọi conversation.

Description là bộ định tuyến. Mình ghi rõ Skill dùng cho business feature. Sửa typo hoặc config nhỏ thì không dùng.

AI làm xong, mình không tin ngay. Mình mở git diff và đọc từng file.

Mình mở Customizations. AGENTS.md và Skill đều xuất hiện. Kiểm chứng cuối: rule có thật sự vào đầu agent không?

Mình hỏi thẳng: Prisma pattern nào bị cấm trong project này? Agent trả danh sách rõ ràng: cấm import prisma client, cấm PrismaClient, cấm schema.prisma, cấm migrate dev. Nó quote thẳng từ AGENTS.md.

> ---
>
> ### 🎬 PROMPT 3 — Kiểm chứng banned patterns từ AGENTS.md (conversation MỚI)
>
> **Mục đích:** Kiểm chứng AGENTS.md đã được nạp thành rule luôn bật.
> Agent phải trả lời bằng quote từ AGENTS.md. Nếu agent đoán hoặc không
> quote được → rule chưa nạp, kiểm tra lại Customizations.
>
> **Conversation:** Conversation MỚI (AGENTS.md đã tồn tại).
>
> ```text
> What Prisma patterns are BANNED in this project?
> List specific imports, commands, and file names that must NOT be used.
> ```
>
> **Kết quả mong đợi:** Agent quote AGENTS.md, liệt kê: cấm `@prisma/client`,
> `PrismaClient`, `schema.prisma`, `migrate dev`, `migrate deploy`,
> `client generation`.
>
> ---

Đây là thứ mình cần nhất: câu trả lời có nguồn. Mở AGENTS.md ra là đối chiếu được, đúng từng dòng.

AGENTS.md không làm AI thông minh hơn. Nó biến kinh nghiệm trong đầu người thành rule mà AI đọc được mỗi conversation.

Nhưng có một điều dễ bỏ qua. Mỗi conversation là stateless. Agent không nhớ conversation trước đã code kiểu gì.

Conversation đầu, code đúng convention. Conversation thứ mười, nó bắt đầu trôi. Đổi naming, bỏ pattern, dùng lại thứ đã cấm. Hiện tượng này gọi là convention drift. AI không sai vì kém. Nó sai vì quên — và nó quên sau mỗi conversation.

AGENTS.md là neo. Mỗi conversation đều bắt đầu từ cùng một bộ rule. Không có neo, năm mươi conversation là năm mươi cách code khác nhau trong cùng một project.

Và còn một cái giá nữa. Không có AGENTS.md, mỗi conversation bạn phải nhắc lại: dùng pattern này, cấm cái kia, structure theo kiểu này. Năm mươi conversation là năm mươi lần gõ cùng instruction. Đó là thuế thời gian bạn đang trả mà không nhận ra. AGENTS.md trả một lần, dùng mãi.

Mình mở conversation sạch khác và yêu cầu sửa typo README. Skill không kích hoạt. Scope đang hoạt động đúng.

> ---
>
> ### 🎬 PROMPT 4 — Test negative: skill KHÔNG nên kích hoạt
>
> **Mục đích:** Prompt không liên quan → skill không được dùng.
>
> **Conversation:** Conversation MỚI.
>
> ```text
> Fix the typo in README.md line 3: change "Tsak" to "Task".
> ```
>
> ---

Giờ nestjs-base-with-ai có hai tầng rõ ràng. Rule luôn bật. Workflow nạp theo nhu cầu.

Trước khi đóng, ba điều đáng nhớ.

Một. AGENTS.md không phải README. README viết cho người đọc — onboarding, business context. AGENTS.md viết cho máy thực thi — command, boundary, banned pattern. Copy README vào AGENTS.md nghĩa là agent đọc cả đoạn giới thiệu sản phẩm vô nghĩa rồi bỏ sót rule quan trọng.

Hai. Khi repo lớn, AI không đọc nổi toàn bộ mỗi conversation. Đổ hết code vào prompt thì gặp hiện tượng Lost in the Middle — LLM chú ý mạnh nhất ở đầu và cuối context, phần giữa bị mờ. AGENTS.md với conditional reading chống lại điều này. Context ngắn, tập trung, không có phần giữa bị bỏ qua.

Ba. AGENTS.md lỗi thời không vô hại. Nó chủ động inject thông tin sai vào mọi conversation. Agent tin tuyệt đối vì đó là rule. Ghi sai command, ghi pattern đã đổi — agent sẽ lặp lại cái sai đó trong mọi file nó tạo. Treat AGENTS.md lỗi thời như bug. Cập nhật nó cùng pull request.

Convention tốt không khóa AI lại. Nó giúp người và AI cùng hiểu project sau sáu tháng.

Project này mới viết, convention còn sạch. Nhưng nếu bạn đang maintain legacy code — project năm bảy năm, pattern cũ nằm lẫn pattern mới — AGENTS.md còn quan trọng hơn. AI đọc code cũ, thấy pattern sai xuất hiện nhiều hơn pattern đúng, rồi bắt chước cái sai. AGENTS.md là chỗ duy nhất nói rõ cái nào bị cấm dù code vẫn còn.

Link Git của nhánh này nằm trong description. Bạn có thể comment convention khó giữ nhất trong project của mình.

Tập sau, access token hết hạn là user phải đăng nhập lại. Ta thêm refresh token rotation để giữ session mượt mà. Mình là Richard. Lập trình là cuộc sống.

---

## PART 2 — SHOT LIST / SCREEN RECORDING GUIDE

> **Setup chung:** IDE One Dark Pro, font JetBrains Mono ≥18px, hide sidebar/minimap khi quay close-up. Che thông tin tài khoản.

| # | Type | Narration match | Nội dung quay | Video source | Thời lượng |
|---|---|---|---|---|---:|
| 0 | [DIAGRAM] | "Mỗi conversation mới, AI lại là một dev mới vào công ty bạn… hóa đơn giải thích lại càng đắt" | Overlay: mỗi conversation mới = 1 dev mới bước vào phòng, chồng hồ sơ "giải thích lại từ đầu" cao dần lên sau 10 lần; voice-over trên diagram, không cần quay mới | cần tạo `scene-00-onboarding-tax.html` | 20s |
| 1 | [IDE] | "AI đọc được code rất tốt" | Mở `users.service.ts`, highlight inject `UsersRepository` → Cmd+Click nhảy sang `users.repository.ts` (contract) → mở `prisma-users.repository.ts`, highlight `implements UsersRepository` | `scene_1.mov` | 15s |
| 2 | [IDE] | "Cho agent đọc toàn bộ codebase" | Conversation đầu tiên; paste prompt audit; agent bắt đầu quét; fast-forward làm nền cho cutaway scene 3–6b | `scene_1.mov` hoặc `scene_8.mov` (kiểm tra) | 15s |
| 3 | [DIAGRAM] | "Cách sửa có hai tầng" | Hai khối: AGENTS.md → Skill; docs nằm dưới AGENTS.md; cutaway trên fast-forward audit | `scene-03-three-layers.html` ✅ đã sửa | 20s |
| 4 | [BROWSER] | "Đây là định dạng mở…" | Mở `agents.md`; highlight 60K+ repo và Agentic AI Foundation | `scene_4_and_5.mov` | 20s |
| 4b | [DIAGRAM] | "Antigravity, Codex, Cơ-xờ…" | Overlay bảng so sánh 5 agent hỗ trợ AGENTS.md | `scene-04-agent-config-comparison.html` ✅ mới | 15s |
| 5 | [BROWSER] | "Kiểm chứng trên Antigravity" | Mở Antigravity Rules docs; highlight `AGENTS.md` và directory scope | `scene_4_and_5.mov` | 20s |
| 6 | [IDE] | "Docs architecture… Hot Memory vs Cold Memory" | Voice-over giải thích Hot Memory vs Cold Memory; zoom conditional reading rules | Voice-over trên diagram 6b | 30s |
| 6b | [DIAGRAM] | "Context window không chứa nổi" | Overlay: repo lớn (nhiều file) vs context window (giới hạn); AGENTS.md chỉ đường đến đúng file | `scene-06b-context-window.html` | 20s |
| 7 | [IDE] | "Agent đọc xong — review" | Dừng tua; convention list hiện ra; highlight đề xuất hash password sai, host phản biện | Kiểm tra trong `scene_8.mov` | 30s |
| 8 | [IDE] | "Cho agent tạo AGENTS.md, docs và Skill" | Host approve; agent tạo files; fast-forward | `scene_8.mov` | 40s |
| 9 | [BROWSER] | "Antigravity dùng progressive disclosure" | Mở Antigravity Skills docs; highlight discovery → activation → execution | Cần quay hoặc voice-over | 20s |
| 10 | [IDE] | "Mở git diff và đọc từng file" | Review diff AGENTS.md, docs và Skill; zoom banned patterns section | `scene_10_1.mov` / `scene_10_2.mov` | 30s |
| 11 | [IDE] | "Customizations: AGENTS.md và Skill" | Customizations → Rules/Skills; quay cả hai đang active | Đã quay (đánh số sai) | 20s |
| 12 | [IDE] | "Prisma pattern nào bị cấm?" | Conversation mới; hỏi banned patterns; agent quote danh sách cấm từ AGENTS.md | `scene_13_1.mov` / `scene_13_2.mov` | 30s |
| 12b | [DIAGRAM] | "Convention drift" | Overlay: 10 conversations không AGENTS.md → code trôi dần; có AGENTS.md → neo giữ | `scene-13b-convention-drift.html` | 25s |
| 12c | [DIAGRAM] | "Prompt repetition tax" | Overlay: 50 conversations × cùng instructions = thuế thời gian; AGENTS.md = trả 1 lần | `scene-13c-prompt-repetition-tax.html` | 15s |
| 13 | [IDE] | "Sửa typo README — Skill không kích hoạt" | Conversation sạch; prompt typo, Skill không kích hoạt | `scene_14_0_skill_not_active.mov` | 15s |
| 14 | [DIAGRAM] | "Ba điều đáng nhớ" | Overlay 3 bullets: (1) AGENTS.md ≠ README (2) Lost in the Middle (3) Stale = bug | `scene-20b-three-takeaways.html` | 30s |
| 14b | [IDE] | "Legacy code — pattern sai nhiều hơn pattern đúng" | Voice-over trên tree view hoặc diagram; nhấn mạnh legacy càng cần AGENTS.md | Voice-over | 15s |

**Tổng: 465s ≈ 7:45 footage. Với khoảng nghỉ review/diff tự nhiên → ~8:50 runtime.**

Scenes 2, 6, 9 có thể voice-over trên footage/diagram có sẵn — không cần quay mới. Scene 12b, 12c, 14, 14b là overlay/voice-over trong edit.

### Scene 1 — cách quay chi tiết

Mục đích cảnh này: cho viewer **nhìn thấy bằng mắt** chuỗi dependency mà agent đọc được trong code — đúng lúc thoại nói "AI đọc được code rất tốt". Không cần nói gì thêm, chỉ để code tự nói. Câu tiếp theo ("Nhưng convention không nằm trong source code") sẽ dẫn thẳng sang scene 2.

Thao tác khi bấm ghi (~15s, nói thoại song song):

1. Mở sẵn `src/modules/users/users.service.ts`, con trỏ đặt tại constructor. Highlight dòng inject `UsersRepository` (kéo select bằng chuột, giữ 2 giây) — thoại: "AI đọc được code rất tốt."
2. `Cmd+Click` vào tên `UsersRepository` → editor nhảy sang `src/modules/users/users.repository.ts`. Scroll chậm qua các method của interface — để khoảng lặng, code tự nói.
3. `Cmd+P` → gõ `prisma-users` → Enter, mở `src/database/prisma-users.repository.ts`. Highlight dòng `class PrismaUsersRepository implements UsersRepository` — thoại: "Nhưng convention không nằm trong source code — nó nằm trong đầu bạn."

Ba bước này chính là "đi theo dependency": service → contract → adapter. Đó là những gì CÓ TRONG CODE — agent đọc được. Cái KHÔNG có trong code (banned patterns, workflow, khi nào đọc file nào) là chủ đề của cả tập.

**Mẹo quay:** tập dượt chuỗi Cmd+Click → Cmd+P trước 2 lần cho mượt; nếu vấp thì quay riêng từng cú nhảy file rồi ghép trong edit. Ẩn sidebar/minimap để code chiếm trọn khung hình.

### Diagram assets

| Scene | File |
|---|---|
| 3 — Hai tầng context | `assets/diagrams/scene-03-three-layers.html` |
| 4b — Agent Config comparison | `assets/diagrams/scene-04-agent-config-comparison.html` |
| 6b — Context window | `assets/diagrams/scene-06b-context-window.html` |
| 12b — Convention drift | `assets/diagrams/scene-13b-convention-drift.html` |
| 12c — Prompt repetition tax | `assets/diagrams/scene-13c-prompt-repetition-tax.html` |
| 14 — Ba điều đáng nhớ | `assets/diagrams/scene-20b-three-takeaways.html` |

### Cấu trúc project files cần tạo khi quay

```text
nestjs-base-with-ai/
├── AGENTS.md                          # Hot Memory
├── docs/
│   ├── architecture.md                # Cold Memory — module map
│   └── database-schema.md             # Cold Memory — Prisma 8 contract
├── .agents/
│   └── skills/
│       └── nest-feature/
│           ├── SKILL.md
│           └── references/
│               └── architecture.md    # deep reference cho skill
└── src/
    └── ...
```

### AGENTS.md mẫu để quay

```markdown
# AGENTS.md — nestjs-base-with-ai

## Stack
NestJS 12, TypeScript 6, Prisma 8, PostgreSQL, Node 24 ESM

## Commands
- Install: `npm install`
- Dev: `npm run start:dev`
- Test: `npm test`
- Lint: `npm run lint`
- E2E: `npm run test:e2e`

## Architecture
When changing module boundaries or dependency direction, read `docs/architecture.md`.

## Database
When changing models, relations or migrations, read `docs/database-schema.md`.
Never use @prisma/client, PrismaClient, or Prisma 7 commands.

## Boundaries
- Controller: thin, no business logic
- Service: explicit business rules, no generic CRUD base
- Repository: contract interface, Prisma adapter separate
- common/: only cross-cutting code with 2+ consumers
```

### SKILL.md mẫu để quay

```markdown
---
name: nest-feature
description: Scaffold or extend a nestjs-base-with-ai NestJS business feature. Use for modules, controllers, services, DTOs and repository boundaries. Do not use for one-line fixes or infrastructure-only changes.
---

Before editing, read `references/architecture.md` and the nearest completed feature.

1. Present the file plan and dependency direction.
2. Wait for approval.
3. Keep controllers thin.
4. Keep business rules explicit in services or use cases.
5. Keep repository contracts independent from Prisma.
6. Never create a generic business CRUD service.
7. For database work, read the Prisma 8 release status and current Prisma 8 docs first.
8. Use contract.prisma, emitted contract artifacts, the Prisma 8 database facade and the Prisma 8 migration workflow.
9. Never use @prisma/client, PrismaClient, client generation, schema.prisma, migrate dev or migrate deploy.
10. Run contract emit and migration check when the contract changes; then run lint, tests and show the diff summary.
```

### Nguồn chính thức — mở trên màn hình khi quay

| Topic | URL |
|---|---|
| AGENTS.md spec | `https://agents.md` |
| Antigravity Rules | `https://www.antigravity.google/docs/rules/` |
| Antigravity Skills | `https://www.antigravity.google/docs/skills?tab=ide` |
| Agent Skills standard | `https://agentskills.io` |

---

## PART 3 — THUMBNAIL IMAGE PROMPTS

1. `A cinematic photograph of a Vietnamese developer sitting in a dark room, neon monitor glow reflecting on their face, the screen shows a glowing file tree with AGENTS.md highlighted in green, code syntax in cyan on dark background, city bokeh through window, shallow depth of field, subject on right leaving empty dark space on left, 16:9, 8k, photorealistic like a high-end tech documentary. Not a screenshot, not a tutorial, not cartoon.`

2. `A cinematic close-up of a dark IDE monitor showing three scattered configuration files merging into one glowing AGENTS.md file, neon green and cyan syntax highlighting on dark background, dramatic rim lighting in purple, code reflecting on developer glasses in foreground, empty left side for text, 16:9, 8k, photorealistic developer documentary style. Not a tutorial screenshot, not cartoon.`

3. `A cinematic late-night coding desk photograph with a developer reviewing a luminous architecture diagram on screen, two connected glowing nodes labeled with abstract code symbols, dark moody background with neon green and cyan accents, mechanical keyboard in foreground, city lights bokeh, subject positioned right, 16:9, 8k, photorealistic tech commercial feel. Not a screenshot, not cartoon.`

---

## PART 4 — TITLES, SEO DESCRIPTION & KEYWORDS

### 4a. Titles (10)

1. AGENTS.md: Một file, nhiều coding agent cùng đọc — NestJS EP06 | Lập trình là cuộc sống
2. Dạy AI nhớ convention bằng 2 tầng context — NestJS EP06 | Lập trình là cuộc sống
3. Code nói cái đang dùng, AGENTS.md nói cái bị cấm — NestJS EP06 | Lập trình là cuộc sống
4. AGENTS.md + Skills: Convention sống trong repo — EP06 | Lập trình là cuộc sống
5. Tại sao AI cùng project mà code kiểu khác nhau? — NestJS EP06 | Lập trình là cuộc sống
6. Hot Memory và Cold Memory: AI đọc đúng, nhớ đúng — EP06 | Lập trình là cuộc sống
7. Viết AGENTS.md cho NestJS: convention một lần, dùng nhiều agent — EP06 | Lập trình là cuộc sống
8. Convention sống trong repo, không phải trong prompt — NestJS EP06 | Lập trình là cuộc sống
9. Agent Skill: đóng gói workflow thành file AI tự kích hoạt — EP06 | Lập trình là cuộc sống
10. AI đọc trọn codebase nhỏ — nhưng convention nằm ở đâu? — NestJS EP06 | Lập trình là cuộc sống

### 4b. SEO Description

```text
AI đọc code rất giỏi. Nhưng convention không phải code. Cái gì bị cấm, workflow chạy thứ tự nào — những thứ này nằm trong đầu bạn, không nằm trong source code. EP06 biến kinh nghiệm đó thành file AI đọc được.

✅ AGENTS.md — định dạng mở được nhiều coding agent hỗ trợ
✅ docs/ — Cold Memory: schema, kiến trúc, AI chỉ đọc khi cần
✅ Agent Skill — đóng gói workflow scaffold feature thành SKILL.md
✅ Demo: banned patterns — agent quote đúng từ AGENTS.md
✅ Demo: Skill scope — kích hoạt đúng task, im lặng khi không liên quan

🔗 AGENTS.md spec: https://agents.md
🔗 Antigravity Rules: https://www.antigravity.google/docs/rules/
🔗 Antigravity Skills: https://www.antigravity.google/docs/skills?tab=ide
🔗 Agent Skills standard: https://agentskills.io

⏱ 0:00 AI đọc code tốt, nhưng convention ≠ code
⏱ 0:30 AGENTS.md — universal standard
⏱ 1:30 Hot Memory và Cold Memory
⏱ 2:20 Review convention AI đề xuất
⏱ 2:50 Tạo AGENTS.md + docs/ + Skill
⏱ 3:30 Agent Skill — progressive disclosure
⏱ 4:30 Kiểm chứng: banned patterns + scope test
⏱ 6:00 Convention drift + prompt repetition tax
⏱ 7:00 Ba điều đáng nhớ — legacy code
⏱ 8:00 Closing

#AGENTS_md #AgentSkill #NestJS #AICoding #PromptEngineering #SoftwareArchitecture #TypeScript #LapTrinhLaCuocSong
```

### 4c. Keywords / Tags

```text
AGENTS.md, agents md nestjs, Antigravity rules, Antigravity skills, agent skill, SKILL.md, hot memory cold memory, ai coding convention, progressive disclosure ai, scaffold nestjs bằng ai, nestjs tập 6, ai context management, prompt engineering coding, ai coding workflow, banned patterns ai, convention drift, lập trình là cuộc sống
```

---

## PART 5 — THUMBNAIL PACKAGE

### Option 1 — khuyên dùng

**Image prompt:**
`A cinematic photograph of a developer silhouette illuminated by dramatic neon green and cyan light from a massive monitor showing a glowing AGENTS.md file, code text floating and reflecting in the dark scene, deep shadows with city bokeh and rain outside window, high contrast, dramatic rim lighting, subject positioned on the right side leaving empty dark space on the left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.`

**Text spec:**
- Line 1: `CODE NÓI` — WHITE `#FFFFFF`
- Line 2: `CÁI ĐANG CÓ` — WHITE `#FFFFFF`
- Line 3: `AGENTS.MD NÓI` — NEON GREEN `#00FF41`
- Line 4: `CÁI BỊ CẤM` — NEON GREEN `#00FF41`

### Option 2

**Image prompt:**
`A cinematic photograph of three scattered glowing configuration files converging into one bright central AGENTS.md file on a dark coding desk, extreme neon lighting in green and purple, code elements floating and exaggerated, deep moody shadows, fog and bokeh, subject area on right, large empty dark space on left for text, 8k, 16:9. Photorealistic, not cartoon or illustration.`

**Text spec:**
- Line 1: `MỘT FILE` — WHITE `#FFFFFF`
- Line 2: `NHIỀU AGENT` — NEON GREEN `#00FF41`
- Line 3: `CÙNG ĐỌC` — NEON GREEN `#00FF41`

### Option 3

**Image prompt:**
`A cinematic photograph of a Vietnamese developer in dramatic rim lighting reviewing a luminous two-layer architecture diagram floating above their dark desk, neon green cyan and purple glow, code syntax reflected on their glasses, city lights through rain-streaked window, subject right side, empty dark left space, 8k, 16:9. Photorealistic, not cartoon or illustration.`

**Text spec:**
- Line 1: `DẠY AI` — WHITE `#FFFFFF`
- Line 2: `NHỚ PROJECT` — NEON GREEN `#00FF41`
- Badge: `2 TẦNG CONTEXT` — small, dark badge `#1a1a2e` with neon border

### Typography specs (áp dụng cả 3 options)

- Canvas 1280×720
- Font: **Anton** (impact) cho hook lines, **JetBrains Mono** (code feel) cho badge/technical terms
- Text block height: mỗi dòng 15–20% frame height (~110–140px trên 1280×720)
- Line spacing 0.85
- Text block: ~1/3 frame width, left side
- Neon glow: duplicate text layer, blur 10px, matching neon color, opacity 65%
- Black outline/stroke 8px trên mọi chữ
- KHÔNG overlap text lên face
- Scan-line noise texture overlay nhẹ trên background
- **Typeset trong Canva.** Giữ bản nền không chữ để dùng lại.

---

## Facts & Sources — Đã kiểm chứng Oct 2026

> [!IMPORTANT]
> Mọi fact dưới đây đã kiểm chứng từ primary source documentation, không từ search summary.

| Fact | Source |
|---|---|
| Antigravity nạp `AGENTS.md` như rule luôn bật theo directory scope | [Antigravity Rules](https://www.antigravity.google/docs/rules/) — "Directory-scoped rules" |
| Antigravity hiển thị rule và skill đang active trong Customizations | [Antigravity Rules](https://www.antigravity.google/docs/rules/) và [Skills](https://www.antigravity.google/docs/skills?tab=ide) |
| Antigravity discover workspace Skill tại `.agents/skills/<name>/SKILL.md` | [Antigravity Skills](https://www.antigravity.google/docs/skills?tab=ide) — "Antigravity IDE skill locations" |
| Antigravity Skill dùng progressive disclosure: discovery → activation → execution | [Antigravity Skills](https://www.antigravity.google/docs/skills?tab=ide) — "How the agent uses skills" |
| Codex tự tìm AGENTS.md theo cây thư mục, file gần hơn có độ ưu tiên cao hơn | [OpenAI Codex Prompting Guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide) — section "Using agents.md" |
| GitHub Copilot đọc AGENTS.md (+ CLAUDE.md, GEMINI.md fallback) | [GitHub docs](https://docs.github.com/en/copilot/customizing-copilot/adding-repository-custom-instructions-for-github-copilot) — section "Agent instructions" |
| Copilot: repo-wide = `.github/copilot-instructions.md`, path-specific = `.github/instructions/*.instructions.md` | GitHub docs — section "Creating custom instructions" |
| Cursor: `.cursor/rules/*.mdc` với YAML frontmatter (description, globs, alwaysApply) | [Cursor Rules](https://cursor.com/docs/rules) |
| AGENTS.md managed by Agentic AI Foundation (Linux Foundation) | agents.md website |
| Convention drift: AI output trôi dần khi không có rule file cố định qua nhiều conversation stateless | [Reddit — r/ClaudeAI discussion](https://www.reddit.com/r/ClaudeAI/) · [amattn.com — context compaction drift](https://amattn.com) |
| Lost in the Middle: LLM chú ý mạnh nhất ở đầu và cuối context, phần giữa bị giảm attention | [Liu et al. 2023 — "Lost in the Middle"](https://arxiv.org/abs/2307.03172) · [Anthropic — Claude Code best practices](https://docs.anthropic.com/en/docs/claude-code) |
| AGENTS.md ≠ README.md: README cho người đọc (onboarding), AGENTS.md cho máy thực thi (commands, boundaries) | [AAIF best practices](https://aaif.io) · [Packmind analysis](https://packmind.com) |
| Stale AGENTS.md = injected hallucination: rule lỗi thời chủ động inject thông tin sai vào mọi conversation | [Promptessor — AGENTS.md maintenance](https://promptessor.com) · [AI Hero — instruction budget](https://aihero.dev) |
| Prompt repetition tax: không có rule file → developer lặp cùng instruction mỗi conversation | Derived from convention drift pattern; community consensus across r/ClaudeAI, r/cursor |
