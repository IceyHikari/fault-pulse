# Fault Pulse

A reproducible seismic score: thirty days of USGS earthquake observations,
drawn with Python and Matplotlib.

[中文说明](README.zh-CN.md) · [Full-size artwork](out/plot.png) · [Process notes](PROCESS.md)

![A thirty-day seismic score plotting earthquake time, reported depth and magnitude](out/plot.png)

## The phenomenon

Earthquakes make the planet's internal movement briefly measurable at the
surface. I am interested in the contrast between the calm appearance of the
ground and the continuous sequence of ruptures recorded underneath it. This
project turns thirty days of observations into a seismic score, with each event
treated as both a measurement and a mark left by the moving Earth.

## The source

The raw data comes from the United States Geological Survey's
[all-earthquakes monthly GeoJSON endpoint](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.geojson),
documented on the [USGS earthquake feed page](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php).
The repository stores one unchanged snapshot fetched on 17 September 2026. It
contains 11,087 events recorded from 18 August to 17 September 2026. Each
GeoJSON feature is one recorded event: `time` is Unix time in milliseconds;
longitude and latitude are decimal degrees; depth is kilometres relative to the
reference surface; and `mag` is the reported, unitless logarithmic magnitude
value, with its scale identified separately by `magType`.

## What the picture shows

The picture retains the 2,067 records classified by USGS as earthquakes with a
magnitude of 2.5 or greater. Two landslide records above the magnitude threshold
are excluded rather than being labelled as earthquakes. Time runs from left to
right, every vertical stem ends at the event's reported depth, circle size
represents magnitude, and colour reinforces depth. The threshold reduces the
visual and regional bias produced by thousands of locally detected
microearthquakes, but does not remove differences in monitoring coverage. Six
qualifying earthquakes have small negative reported depths and therefore sit
just above the zero reference line rather than being silently changed.

The score shows a continuous field of mostly shallow events punctuated by a few
large or unusually deep shocks. It deliberately hides longitude and latitude so
that time and depth become the main structure. It also omits uncertainty, felt
reports and geological mechanism; consequently, it is not a map of earthquake
risk or a complete record of everything the Earth did.

## Run it

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git,
then clone the repository so the cached data is available alongside the script:

```sh
git clone https://github.com/IceyHikari/fault-pulse.git
cd fault-pulse
uv run plot.py
```

The script declares Python 3.10 or newer and Matplotlib in its inline metadata.
uv manages the script environment and installs its declared dependency; the
first run may require internet access to obtain Python and packages.

The plot reads `data/usgs-earthquakes-past-30-days.geojson` from this checkout,
rather than downloading a new feed. It creates `out/plot.png`, overwriting that
image if it already exists. Open the PNG after the command finishes; no plot
window is opened. Keeping the bundled snapshot preserves the time period
described above.

### Make your own view

Use the same snapshot with a different magnitude threshold, or export a vector
image for closer inspection and sharing:

```sh
uv run plot.py --min-magnitude 4 --output out/magnitude-4.svg
uv run plot.py --min-magnitude 5 --output out/magnitude-5.png
uv run plot.py --min-magnitude 4 --output out/magnitude-4.csv
uv run plot.py --help
```

To use another local USGS monthly GeoJSON snapshot, pass `--input`. The
command reads that file directly and leaves the bundled snapshot untouched.

```sh
uv run plot.py --input ./another-month.geojson --output out/another-month.svg
```

The event count, magnitude threshold and selected events' UTC date range in the
caption follow the data actually plotted. The horizontal axis keeps the full
snapshot's observed time span, and marker sizes keep the same magnitude scale
across filters. Lowering the threshold includes more locally detected
events; it does not make the sample globally uniform.

Custom output paths are relative to your current directory. Parent directories
are created as needed, and an existing file at the chosen path is overwritten.
CSV exports the same filtered earthquakes in UTC time order, with USGS event
ID, UTC timestamp, reported magnitude, magnitude type and depth in kilometres.
Use the event ID to look up the original record in the input GeoJSON.
A threshold matching no earthquakes reports an error before writing output.
The bundled data stays fixed.

## Feedback

Ideas for improving legibility, the visual encoding or reproducibility are
welcome in [Issues](https://github.com/IceyHikari/fault-pulse/issues). Include the
command you tried and the result you expected. See [PROCESS.md](PROCESS.md) for
the design decisions and iteration history.
