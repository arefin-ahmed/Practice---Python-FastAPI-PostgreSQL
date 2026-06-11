from direct.showbase.ShowBase import ShowBase
from panda3d.core import Texture, CardMaker, Vec3

class MinecraftCharacter(ShowBase):
    def __init__(self):
        super().__init__()

        self.disableMouse()
        self.camera.setPos(0, -25, 5)
        self.camera.lookAt(0, 0, 2)

        # Load your image as texture
        self.skin = self.loader.loadTexture("/mnt/data/15 - Copy.png")

        # Build character
        self.build_character()

    def make_cube(self, pos, scale):
        """Create a cube using 6 planes (Minecraft style block)"""
        cm = CardMaker("cube")
        node = self.render.attachNewNode("cube-parent")

        faces = [
            ((0, 1, 0), (0, 0, 90)),     # front
            ((0, -1, 0), (0, 180, 90)),  # back
            ((1, 0, 0), (0, 90, 90)),    # right
            ((-1, 0, 0), (0, -90, 90)),  # left
            ((0, 0, 1), (90, 0, 0)),     # top
            ((0, 0, -1), (-90, 0, 0)),   # bottom
        ]

        for i, (offset, hpr) in enumerate(faces):
            card = cm.generate()
            face = node.attachNewNode(card)
            face.setTexture(self.skin)
            face.setPos(offset[0]*scale, offset[1]*scale, offset[2]*scale)
            face.setHpr(hpr)
            face.setScale(scale)
        
        node.setPos(*pos)
        return node

    def build_character(self):
        # Head
        self.make_cube((0, 0, 4), 1)

        # Body
        self.make_cube((0, 0, 2), 1.2)

        # Left arm
        self.make_cube((-2, 0, 2), 0.8)

        # Right arm
        self.make_cube((2, 0, 2), 0.8)

        # Left leg
        self.make_cube((-0.7, 0, 0), 0.9)

        # Right leg
        self.make_cube((0.7, 0, 0), 0.9)


app = MinecraftCharacter()
app.run()