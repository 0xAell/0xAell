# The night timetable

[← Ael](https://github.com/0xAell) · [Waypoint](https://github.com/0xAell/Waypoint) · [Full timetable](https://github.com/0xAell/Waypoint/blob/main/docs/journeys.md)

![A wizard points to a constellation above the lake. Twelve lines join the stars.](assets/profile-header.svg)

Each star over the lake is a stop on Line 13. The gold ones are where you board. The wizard has picked **Signal fires**.

Choose a ticket to open that route in the browser. Take a **Window seat** and let Mr. March drive. Try **By winter light** first. Watch the passenger with the glass lamp as you reach Lantern Marsh.

<p align="center">
<!-- tickets -->
  <a href="https://0xaell.github.io/Waypoint/#ride/119.117.109.52.102.118.75.100"><img src="assets/line-13/01.svg" width="250" alt="Ride By winter light. 8 stops, 25:37."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/68.92.85.64.87.84.111"><img src="assets/line-13/02.svg" width="250" alt="Ride Last train home. 7 stops, 25:19."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/1.2.5.6.11.10.3"><img src="assets/line-13/03.svg" width="250" alt="Ride After hours. 7 stops, 25:58."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/41.47.62.49.103.48.105"><img src="assets/line-13/04.svg" width="250" alt="Ride The high pass. 7 stops, 26:27."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/78.81.38.37.14.51.114.104"><img src="assets/line-13/05.svg" width="250" alt="Ride Off the path. 8 stops, 28:11."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/101.94.25.13.71.76.31"><img src="assets/line-13/06.svg" width="250" alt="Ride Soundings. 7 stops, 26:39."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/79.42.65.40.70.12.93"><img src="assets/line-13/07.svg" width="250" alt="Ride Little orbit. 7 stops, 24:44."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/23.15.74.9.113.107.108"><img src="assets/line-13/08.svg" width="250" alt="Ride Second shadows. 7 stops, 24:14."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/63.35.50.115.99.98.21"><img src="assets/line-13/09.svg" width="250" alt="Ride Letters never sent. 7 stops, 27:11."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/116.112.90.89.88.91.86"><img src="assets/line-13/10.svg" width="250" alt="Ride Windows at dawn. 7 stops, 23:12."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/4.77.45.43.36.120.80.44.16"><img src="assets/line-13/11.svg" width="250" alt="Ride Signal fires. 9 stops, 30:45."></a>
  <a href="https://0xaell.github.io/Waypoint/#ride/7.39.82.83.106.34.110.46"><img src="assets/line-13/12.svg" width="250" alt="Ride Along for the ride. 8 stops, 24:33."></a>
<!-- /tickets -->
</p>

## How the sky works

Each constellation is a line in [the SVG](assets/profile-header.svg). Its points follow one [set of songs](https://github.com/0xAell/Waypoint/blob/main/game/src/album/sets.json) in order. The ticket uses the same points as the header, scaled to fit beside a drawing of the first stop.

The game [reads the stop numbers from the link](https://github.com/0xAell/Waypoint/blob/main/game/src/album/tape.ts). Try [a two-stop ride from Lantern Marsh to Amber Junction](https://0xaell.github.io/Waypoint/#ride/119.68), then [take the same trip backwards](https://0xaell.github.io/Waypoint/#ride/68.119). Only the order of two numbers changes.

[The ticket printer](tools/sky.py) checks that every song has one star and every ticket matches the timetable. With this profile and Waypoint checked out side by side, run it in the profile directory with Python 3.9 or newer. Add `--write` to redraw the tickets.

```sh
python3 tools/sky.py ../Waypoint
```

[Read about the journey clock](TIMING.md#give-the-bus-one-clock) · [See all projects](PROJECTS.md)
