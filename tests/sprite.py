import os
import sys
from pathlib import Path

os.environ["KANDINSKY_ZOOM_RATIO"] = "3"
test_dir = Path(__file__).resolve().parent
mage_dir = test_dir.parent / "src" / "mage-numworks"
sys.path.insert(0, str(mage_dir))
import mage


class MainScene(mage.Scene):
    def render(self):
        if not self.is_dirty():
            return

        print(mage.list_sprites())
        mage.draw_sprite("star", 116, 103)

        mage.draw_sprites([
            ("heart", 140, 103),
            ("rocket", 164, 103),
            ("slime", 188, 103),
        ])
        self.mark_clean()


if __name__ == "__main__":
    os.chdir(test_dir) # set the dir to find the sprites after loading mage
    app = mage.App(debug=True)
    app.scenes.push(MainScene())
    app.run()
