# pairwise-iron-flower-splash

## 领域

游戏、图形与多媒体

## 主题

打铁花的粒子发射余量与拖尾积分

## 说明

发射按时间累积余量、拖尾按子步积分、缓冲按帧槽双缓冲。

初始状态下 `graphics/ironflower.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
