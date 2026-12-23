# Style and framing

- **Frame.** 1080 x 1920. Titles sit between y 200 and 560, captions at y 1262. The hero object belongs between y 600 and 1200.
  `look(position, target, fov, roll, lift)`: a more negative `lift` moves the picture down, away from the title.
- **Depth.** Every shot needs something near, a hero in the middle, and a softly blurred city or room behind. Set `post.focus` to the
  distance of the hero.
- **Colour.** Ink `#14172E`, cream `#FFF4E0`, gold `#FFD166` for money, teal `#2EC4B6` for yes, red `#E63946` for no. Give each world its own
  background: night purple, pink for the doughnut, warm office, blue TV wall.
- **Outlines.** Call `cut(group)` on everything solid. Hero objects take `rim` 9-14, small ones 5-7. A model without its cream rim looks unfinished.
- **Motion.** The camera always drifts (`io(seg(l,0,dur))`), roll stays under 0.07. Things arrive with `back()`, land with `hit()`, and shots
  change with a whip pan.
- **Host.** One character per film with a face: smug, wow, worry, happy. It reacts to the number. It must never hide behind a caption.
- **Hands.** The viewer's own hand holding a card, ticket or sign is the strongest shot. Use it at least once.
- **Numbers.** Show them as objects as well as text: stacks of cash, a doughnut that fills to 85%, a wall of TVs, a crowd.
- **Brands.** Use a real company's name as plain text only when it is a fact in the story. All other ads are made up. Never draw real logos.
- **Not this.** Flat 2D cut-outs, stock photos, empty rooms, a static camera, or a shot that is only text.
