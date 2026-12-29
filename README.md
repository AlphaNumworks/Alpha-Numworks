# Mage Numworks

This is a port of [alpha OS](https://AlphaNumworks/Alpha)'s `mage` micropython module,
so you can dev some scripts on your computer and they will work on your Alpha Calculator.

This script depends of `kandinsky` and `ion-numworks`. However, this two module will mostly be used
alongside `alpha-numworks` by you to make your game.

## Sprites

Place your Alpha OS `.spr` files in the directory you run the script from.
Each file contains 256 bytes of RGBA2222 pixel data for a 16 × 16 sprite.
Use sprite names without their extensions. On PC, `list_sprites()` returns
those names in alphabetical order.

```py
import mage

print(mage.list_sprites())
mage.draw_sprite("player", 10, 20)
mage.draw_sprites([("player", 10, 20), ("tree", 40, 20)])
```

\> *Awoo*
