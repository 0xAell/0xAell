# Who keeps time?

[← Ael’s profile](https://github.com/0xAell) · [Project index](PROJECTS.md)

A singer holds a vowel a beat longer the second time around. A player skips a battle. A bus passenger raises a hand as the light outside changes.

I keep coming back to the same question across films and games. **When two things fall out of step, which one should the audience trust?**

## Let the singer lead

<a href="https://www.youtube.com/watch?v=QCS4topzxc8"><img src="assets/waypoint/little-sun-canyon.gif" width="420" alt="Sunlight crossing the canyon in Little Sun by Settlers"></a>

Try [Little Sun](https://www.youtube.com/watch?v=QCS4topzxc8) twice. Follow the words you understand on the first pass. On the second, listen for the first consonant of a line and watch the other language.

For **Waypoint**, I translate the whole line before pairing words. Suppose a singer sings *дом* and the English line says *the house*. I can light both English words on one cue. If an adjective belongs on the other side of the noun in translation, its cue travels with its meaning.

Copying the timing of a chorus would save a lot of work. It would also erase a small piece of the performance each time the singer came in a little later. [Each repeat gets its own timing.](https://github.com/0xAell/Waypoint/blob/main/docs/how-its-made.md#one-voice-two-ways-to-read-it)

## Let the player wait

<a href="https://github.com/0xAell/Ante-Motum/blob/main/docs/audio.md"><img src="assets/ante-motum/clock-in.jpg" width="420" alt="The red figure at the counter in Ante Motum"></a>

In **Ante Motum**, an upright piano plays E, A, D, C, A. The clerk behind the glass answers it backwards. The player might punch the card straight away. They might wait a minute. Both phrases follow the same chord changes so the answer can come late and still belong to the piece.

[Listen to the 24-second scene](https://github.com/0xAell/Ante-Motum/raw/main/audio/listen/in-game-mix.mp3) and notice when the clerk’s part comes forward. The [sound notes](https://github.com/0xAell/Ante-Motum/blob/main/docs/audio.md) explain what happens to a pane of breaking glass as the room slows down.

## Skip the wait, keep every blow

<a href="https://0xaell.github.io/Ashen-Hallow/#v1-ORC-veteran-413"><img src="assets/ashen-hallow/battle.jpg" width="420" alt="Two formations face each other in Ashen Hallow"></a>

In **Ashen Hallow**, try the [same opening](https://0xaell.github.io/Ashen-Hallow/#v1-ORC-veteran-413) twice. Keep your orders the same. Watch one fight and skip the other.

Matching winners would be a weak test. A veteran could take an extra hit, or the chronicle could credit the wrong fighter. The simulation runs in [120 ms steps](https://github.com/0xAell/Ashen-Hallow/blob/main/docs/ARCHITECTURE.md). The [regression test](https://github.com/0xAell/Ashen-Hallow/blob/098a7607ea86f5666f5c1facab73131ae8b5f3b7/scripts/testCampaigns.ts#L147-L155) advances one recording twice before finishing it, finishes a second immediately, then compares every frame and the strike log.

## Give the bus one clock

Try a [window seat in Waypoint](https://0xaell.github.io/Waypoint/#ride/82.68.119). Look at the passenger, then at the lights outside and the words on the display. All three are telling you where you are in the same journey.

If I gave each part its own timer, I’d have three answers to a simple question. How far into the trip are we? Instead the [journey clock](https://github.com/0xAell/Waypoint/blob/main/game/README.md#songs-between-stops) directs the passenger’s gestures, the lights and both reading displays.

## Explain why the ferry leaves without you

<a href="https://0xaell.github.io/Tervain/v0.0.1191/"><img src="assets/tervain/sundered-accord-chart.jpg" width="420" alt="The chart of the six shores around Moot Isle"></a>

In **Tervain**, a ferry arrives on schedule at Wellcross. You can see it, walk up to it and still be refused passage. Six realms have to agree to meet before the captain can take you.

[Ask the harbourmaster](https://0xaell.github.io/Tervain/v0.0.1191/) with **E**, leave with **Esc**, then check Wellcross on the map with **M**. Does his answer explain what you need to do next? I can [trace the condition from the conversation to the ferry](https://github.com/0xAell/Tervain/blob/main/docs/production/case-study.md#the-moot-ferry). To find out whether the clue worked, I need to watch where a new player goes.

[All projects and credits →](PROJECTS.md)
