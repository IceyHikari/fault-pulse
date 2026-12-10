# Fault Pulse / 地震脉冲

[English](README.md) · [查看原尺寸作品](out/plot.png) · [创作过程](PROCESS.md)

用 Python 和 Matplotlib 把三十天的 USGS 地震观测画成一张“地震乐谱”：
横轴是时间，竖线终点是报告深度，圆点大小表示震级，颜色辅助表示深度。

![三十天的地震乐谱：横轴为时间、纵轴为报告深度、圆点大小为震级](out/plot.png)

## 数据与阅读方式

项目保留了 2026 年 9 月 17 日获取的 USGS 月度 GeoJSON 原始快照，包含
2026 年 8 月 18 日至 9 月 17 日的 11,087 条事件。默认图筛选其中类型为地震、
震级不小于 2.5 的 2,067 条记录；两条达到震级门槛的滑坡事件未被算作地震。

- 时间统一按 UTC 显示。
- 深度单位为千米。六条符合默认条件的地震具有小幅负报告深度，图中保留原值。
- 震级是对数度量；圆点是用于比较的视觉编码，不表示释放能量的线性比例。
- 图中省略了经纬度、测量不确定性、震感报告和地质机制。观测覆盖也不均匀，
  因而这张图不能当作地震风险地图或全球地震的完整记录。

数据来源：[USGS GeoJSON feed 说明](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php)。
本项目读取仓库中固定的快照，不会在绘图时下载最新事件。

## 运行与导出

安装 [uv](https://docs.astral.sh/uv/getting-started/installation/) 和 Git 后运行：

```sh
git clone https://github.com/IceyHikari/fault-pulse.git
cd fault-pulse
uv run plot.py
```

uv 会根据脚本声明准备 Python 3.10 或更新版本及 Matplotlib；首次运行可能需要联网。
默认结果为 `out/plot.png`，不会打开绘图窗口。已有同名图片会被覆盖。

也可以改变震级门槛，或导出便于放大和分享的 SVG：

```sh
uv run plot.py --min-magnitude 4 --output out/magnitude-4.svg
uv run plot.py --min-magnitude 5 --output out/magnitude-5.png
uv run plot.py --min-magnitude 4 --output out/magnitude-4.csv
uv run plot.py --help
```

已有其他 USGS 月度 GeoJSON 快照时，可以用 `--input` 指定本地文件。
命令直接读取该文件，仓库自带的快照会保留。

```sh
uv run plot.py --input ./another-month.geojson --output out/another-month.svg
```

图上的数量、震级门槛及所选事件的 UTC 日期范围随实际筛选结果变化。横轴保留整个
快照的观测时间范围，圆点大小也使用同一套震级编码，方便对照不同筛选结果。
降低门槛会纳入更多局部监测到的小地震，不代表数据更均匀。

自定义输出路径相对于当前工作目录，所需父目录会自动创建，同名文件会被覆盖。
CSV 按 UTC 时间排序，包含与绘图相同的地震记录，列出 USGS 事件编号、UTC 时间、
报告震级、震级类型与深度（千米）。可以用事件编号在输入的 GeoJSON 中查找对应记录。
若没有事件符合条件，命令会在写入前报错。

## 反馈

欢迎通过 [Issues](https://github.com/IceyHikari/fault-pulse/issues) 提出可读性、
视觉编码或运行方面的建议，附上使用的命令和预期结果即可。
[PROCESS.md](PROCESS.md) 保留了设计决策与迭代记录。
