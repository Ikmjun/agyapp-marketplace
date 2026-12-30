---
name: android-compose
description: 协助开发与调试 Android Kotlin / Jetpack Compose 应用，规避布局塌陷、线程与状态管理常见陷阱。
---

# Android Compose 开发助手

## 高频避坑清单
1. **禁止嵌套同向滚动 + `weight`**：外层已有 `verticalScroll` 时，内层再用 `weight(1f, fill=false).verticalScroll(...)` 容易把内容压成 `0dp`。
2. **弹窗树丢失 `CompositionLocal`**：Dialog / BottomSheet 是独立窗口，内部依赖自定义 Backdrop 等 Local 的组件需显式确认作用域。
3. **禁止在子线程写状态**：`thread {}` 里直接改 `mutableStateOf` 或弹 `Toast` 会带来竞态或崩溃，统一用 `viewModelScope` / `rememberCoroutineScope` + `withContext(Dispatchers.IO)`。
4. **防止长按/连点竞态**：对安装、启停、网络请求等操作加 `busy` 状态保护。
5. **列表 key 稳定**：`LazyColumn` / `items` 使用稳定的业务 ID 作为 `key`，避免重组闪烁与状态错位。
