from panda3d.core import *
from panda3d.bullet import *
from direct.showbase.ShowBase import ShowBase
from direct.gui.OnscreenText import OnscreenText

def clamp(value, min_val, max_val):
    return max(min_val, min(value, max_val))

class MarbleRace(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)

        # 物理エンジン
        self.physics_world = BulletWorld()
        self.physics_world.setGravity(Vec3(0, 0, -9.81))

        # 坂道（白黒）
        course_shape = BulletBoxShape(Vec3(5, 500, 0.5))
        course_node = BulletRigidBodyNode('Course')
        course_node.addShape(course_shape)
        course_np = self.render.attachNewNode(course_node)
        course_np.setPos(0, 0, 0)
        course_np.setHpr(0, 5, 0)
        self.physics_world.attachRigidBody(course_node)

        course_model = loader.loadModel('models/box')
        course_model.reparentTo(course_np)
        course_model.setScale(5, 500, 0.5)
        course_model.setColor(0.8, 0.8, 0.8, 1)  # 白黒グレー

        # 左側の柵
        left_fence_shape = BulletBoxShape(Vec3(0.2, 500, 1.5))
        left_fence_node = BulletRigidBodyNode('LeftFence')
        left_fence_node.addShape(left_fence_shape)
        left_fence_np = self.render.attachNewNode(left_fence_node)
        left_fence_np.setPos(-5.2, 0, 1.5)
        self.physics_world.attachRigidBody(left_fence_node)

        left_fence_model = loader.loadModel('models/box')
        left_fence_model.reparentTo(left_fence_np)
        left_fence_model.setScale(0.2, 500, 1.5)
        left_fence_model.setColor(0.3, 0.3, 0.3, 1)

        # 右側の柵
        right_fence_shape = BulletBoxShape(Vec3(0.2, 500, 1.5))
        right_fence_node = BulletRigidBodyNode('RightFence')
        right_fence_node.addShape(right_fence_shape)
        right_fence_np = self.render.attachNewNode(right_fence_node)
        right_fence_np.setPos(5.2, 0, 1.5)
        self.physics_world.attachRigidBody(right_fence_node)

        right_fence_model = loader.loadModel('models/box')
        right_fence_model.reparentTo(right_fence_np)
        right_fence_model.setScale(0.2, 500, 1.5)
        right_fence_model.setColor(0.3, 0.3, 0.3, 1)

        # 標識（100mごと）
        for i in range(1, 11):
            y_pos = i * 100
            sign = loader.loadModel('models/box')
            sign.reparentTo(self.render)
            sign.setScale(1, 1, 3)
            sign.setPos(0, y_pos, 1.5)

            text = OnscreenText(text=f"{y_pos}m", pos=(0, 0), scale=0.1, fg=(1,1,1,1))
            text.reparentTo(sign)

        # プレイヤー球（黄色）
        self.ball_np, self.ball_node = self.create_ball(pos=Vec3(-2, 0, 5), color=(1, 1, 0, 1))

        # AI球（シアン）
        self.ai_ball_np, self.ai_ball_node = self.create_ball(pos=Vec3(2, 0, 5), color=(0, 1, 1, 1))
        self.ai_ball_node.applyCentralImpulse(Vec3(0, 50, 0))

        # キー入力管理
        self.keys = {"w": False, "a": False, "s": False, "d": False}
        for key in self.keys:
            self.accept(key, self.set_key, [key, True])
            self.accept(f"{key}-up", self.set_key, [key, False])

        # マウス視点変更
        self.mouse_look = False
        self.last_mouse_pos = None
        self.accept("mouse3", self.set_mouse_look, [True])
        self.accept("mouse3-up", self.set_mouse_look, [False])

        # カメラ初期位置
        self.camera.setPos(0, -20, 10)
        self.camera.lookAt(self.ball_np)

        # 更新タスク
        self.taskMgr.add(self.update, 'update')

    def set_key(self, key, value):
        self.keys[key] = value

    def set_mouse_look(self, value):
        self.mouse_look = value
        if value and self.mouseWatcherNode.hasMouse():
            self.last_mouse_pos = (self.mouseWatcherNode.getMouseX(), self.mouseWatcherNode.getMouseY())
        else:
            self.last_mouse_pos = None

    def create_ball(self, pos, color):
        ball_shape = BulletSphereShape(0.5)
        ball_node = BulletRigidBodyNode('Ball')
        ball_node.setMass(1.0)
        ball_node.addShape(ball_shape)
        ball_np = self.render.attachNewNode(ball_node)
        ball_np.setPos(pos)
        self.physics_world.attachRigidBody(ball_node)

        ball_model = loader.loadModel('models/smiley')
        ball_model.reparentTo(ball_np)
        ball_model.setScale(0.5)
        ball_model.setColor(*color)

        return ball_np, ball_node

    def update(self, task):
        dt = globalClock.getDt()
        self.physics_world.doPhysics(dt)

        # WASD操作
        force = Vec3(0, 0, 0)
        speed = 30
        if self.keys["w"]: force += Vec3(0, speed, 0)
        if self.keys["s"]: force += Vec3(0, -speed, 0)
        if self.keys["a"]: force += Vec3(-speed, 0, 0)
        if self.keys["d"]: force += Vec3(speed, 0, 0)

        if force.length() > 0:
            self.ball_node.applyCentralImpulse(force * dt)

        # カメラ処理
        ball_pos = self.ball_np.getPos()
        if self.mouse_look and self.mouseWatcherNode.hasMouse():
            current_mouse = (self.mouseWatcherNode.getMouseX(), self.mouseWatcherNode.getMouseY())
            if self.last_mouse_pos:
                dx = current_mouse[0] - self.last_mouse_pos[0]
                dy = current_mouse[1] - self.last_mouse_pos[1]

                heading = dx * -100
                pitch = dy * 50

                self.camera.setH(self.camera.getH() + heading)
                self.camera.setP(clamp(self.camera.getP() + pitch, -45, 45))

            self.last_mouse_pos = current_mouse
        else:
            self.camera.setPos(ball_pos + Vec3(0, -10, 5))
            self.camera.lookAt(self.ball_np)

        return task.cont

app = MarbleRace()
app.run()