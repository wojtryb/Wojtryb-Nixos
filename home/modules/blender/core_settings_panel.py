import bpy
import math
from collections import defaultdict
from typing import Callable
from bpy.types import (Panel, Operator)


bl_info = {
    "name": "Core Settings Panel Add-on",
    "blender": (5, 2, 1),
    "category": "Object",
}


def _update_denendencies():
    def update_driver(obj):
        try:
            for fc in obj.animation_data.drivers:
                fc.driver.expression = fc.driver.expression
        except:
            pass
    for obj in bpy.data.objects:
        update_driver(obj)


class GodClass():

    @classmethod
    def _create_class(cls, execute: Callable[[], None]):
        snakecase_name = execute.__name__

        ret = type(snakecase_name, (Operator,), {})

        def decorated_execute(self, context):
            execute()
            _update_denendencies()
            return {'FINISHED'}

        setattr(ret, "execute", decorated_execute)
        setattr(ret, "bl_idname", f"object.{snakecase_name}")
        setattr(ret, "bl_label", snakecase_name.replace("_", " "))
        setattr(ret, "__doc__", execute.__doc__)
        return ret

    @classmethod
    def get_pixel_size(cls):
        handle = bpy.context.scene.render
        pixel_size_map = {
            "CYCLES": {
                False: "1",
                True: "1",
            },
            "BLENDER_EEVEE": {
                False: "2",
                True: "2",
            },
            "BLENDER_WORKBENCH": {
                False: "1",
                True: "1",
            }
        }
        quality = handle.use_simplify
        return pixel_size_map[handle.engine][quality]

    @classmethod
    def toggle_quality(cls):
        handle = bpy.context.scene.render
        handle.use_simplify = not handle.use_simplify

        bpy.context.scene.render.preview_pixel_size = cls.get_pixel_size()

        # Notify every object with _Simplify property about the change of quality
        for obj in bpy.data.objects:
            if "_Simplify" in obj:
                obj["_Simplify"] = handle.use_simplify

    @classmethod
    def _update_after_engine_change(cls):
        # Adjust pixel size of rendering engine
        bpy.context.scene.render.preview_pixel_size = cls.get_pixel_size()

        # Notify every object with _Eevee property about the change of engine
        for obj in bpy.data.objects:
            if "_Eevee" in obj:
                obj["_Eevee"] = bpy.context.scene.render.engine == "BLENDER_EEVEE"

    @classmethod
    def pick_engine_workbench(cls):
        bpy.context.scene.render.engine = "BLENDER_WORKBENCH"

    @classmethod
    def pick_engine_eevee(cls):
        bpy.context.scene.render.engine = "BLENDER_EEVEE"
        cls._update_after_engine_change()

    @classmethod
    def pick_engine_cycles(cls):
        bpy.context.scene.render.engine = "CYCLES"
        cls._update_after_engine_change()

    ROTATIONS = defaultdict(lambda :0.0, {
            "studio_small_01_8k.exr": -15.0,
            "photo_studio_loft_hall_8k.exr": 107.0,
            "spiaggia_di_mondello_8k.exr": 11.6,
            "wooden_studio_07_4k.exr": 47.1,
            "cape_hill_8k.exr": 63.0,
            "ferndale_studio_02_4k.exr": 15.2,
            "ferndale_studio_12_4k.exr": -20.0,
            "ferndale_studio_10_4k.exr": -83.0,
            "venice_sunset_8k.exr": -90.0,
            "historic_cloister_passage_8k.exr": -21.5,
        })

    @classmethod
    def rotate_studio_light(cls):
        light = bpy.context.space_data.shading.studio_light
        rotation = math.radians(cls.ROTATIONS[light])
        bpy.context.space_data.shading.studiolight_rotate_z = rotation

    @classmethod
    def return_classes(cls):
        return [
            cls._create_class(cls.pick_engine_workbench),
            cls._create_class(cls.pick_engine_eevee),
            cls._create_class(cls.pick_engine_cycles),
            cls._create_class(cls.rotate_studio_light),
            cls._create_class(cls.toggle_quality),
        ]


# ------------------------------------------------------------------------
#    Panel in Object Mode
# ------------------------------------------------------------------------

class UI(Panel):
    bl_idname = "object.core_settings_panel"
    bl_label = "Core Settings"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Scene"

    @classmethod
    def poll(self, context):
        return context.object is not None

    def draw(self, context):
        layout = self.layout

        col = layout.column(align=True)
        col.prop(bpy.context.space_data.shading, 'studio_light')
        row = col.row()
        row.prop(bpy.context.space_data.shading, 'studiolight_rotate_z')
        row.operator(f"object.rotate_studio_light", text="Rotate")
        col.prop(bpy.data.scenes["Scene"].render, 'preview_pixel_size')
        col.prop(bpy.data.scenes["Scene"].render, 'simplify_subdivision')

        col = layout.column(align=True)
        row = col.row(align=True)
        row.operator(f"object.pick_engine_workbench", text="Workbench")
        row.operator(f"object.pick_engine_eevee", text="EEVEE")
        row.operator(f"object.pick_engine_cycles", text="Cycles")
        col.operator(f"object.toggle_quality", text="Toggle Quality")


registered_classes = []


def register():
    bpy.utils.register_class(UI)
    for operator in GodClass.return_classes():
        bpy.utils.register_class(operator)
        registered_classes.append(operator)


def unregister():
    bpy.utils.unregister_class(UI)
    for operator in registered_classes:
        bpy.utils.unregister_class(operator)


if __name__ == "__main__":
    register()
