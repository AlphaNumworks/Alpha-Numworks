import os
import sys
from pathlib import Path

os.environ["KANDINSKY_ZOOM_RATIO"] = "3"
test_dir = Path(__file__).resolve().parent
alpha_dir = test_dir.parent / "src" / "alpha-numworks"
sys.path.insert(0, str(alpha_dir))
import mage as alpha


class MainScene(alpha.Scene):
    def render(self):
        if not self.is_dirty():
            return

        print(alpha.list_sprites())
        alpha.draw_sprite("star", 116, 103)

        alpha.draw_sprites([
            ("heart", 140, 103),
            ("rocket", 164, 103),
            ("slime", 188, 103),
        ])
        self.mark_clean()


if __name__ == "__main__":
    os.chdir(test_dir) # set the dir to find the sprites after loading alpha
    app = alpha.App(debug=True)
    app.scenes.push(MainScene())
    app.run()
