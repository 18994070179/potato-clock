# potato-clock

土豆造型的桌面时钟 — 同时显示模拟指针表盘和数字时间。

## 实验目的

- 把 HTML/CSS 的 "土豆钟表" 迁移到 Python Tkinter
- 验证 Tkinter Canvas 画图能力是否适合做趣味 UI
- 练习纯函数提取和 pytest 单元测试

## 结论

Tkinter Canvas 可以胜任。纯函数提取让核心逻辑可测试，GUI 层只负责渲染。

**保留** — 可能升级为番茄钟版本。

## 用法

```bash
python src/potato_clock.py
```

## 依赖

- Python 3.11+
- tkinter（Python 内置，Linux 需 `sudo apt install python3-tk`）
