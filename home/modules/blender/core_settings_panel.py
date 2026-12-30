import bpy
import math
from itertools import count
from pathlib import Path
from typing import Callable


bl_info = {
    "name": "Core Settings Panel Add-on",
    "blender": (5, 2, 1),
    "category": "Object",
}


class Separator:
    pass


ROT_DICT = dict[str | Separator, list[float]]


class Lights:
    def __init__(self, grouped_rotations: dict[str, ROT_DICT]) -> None:
        self.grouped_rotations = grouped_rotations

    @property
    def rotations(self) -> ROT_DICT:
        ret: ROT_DICT = {}
        for group in self.grouped_rotations.values():
            ret.update(group)
        return ret

    def __getitem__(self, name: str) -> list[float]:
        rotations = self.rotations
        if name in rotations:
            return self.rotations[name]
        return [0.0]


ROTATIONS = Lights({
    "STUDIO": {
        "photo_studio_loft_hall_8k.exr": [107.0, -120.0, -77.1, -11.9, 1.3, 43.6],
        "studio_small_01_8k.exr": [-15.0, 33.6, 76.4, 126.7, 177.4, -158.2, -100.6],
        Separator(): [0.0],
        "ferndale_studio_10_4k.exr": [-83.0, 64.8, 97.8, 177.2],
        "ferndale_studio_02_4k.exr": [15.2],
        "ferndale_studio_04_4k.exr": [0.0],
        "ferndale_studio_12_4k.exr": [-20.0],
        Separator(): [0.0],
        "studio_small_08_8k.exr": [0.0],
        "pav_studio_02_4k.exr": [0.0],
        Separator(): [0.0],
        "wooden_studio_07_4k.exr": [45.0],
        "wooden_studio_10_4k.exr": [0.0],
    },
    "HARD OUTSIDE": {
        "cape_hill_8k.exr": [63.0, 102.2, 157.1, -130.2, -87.9],
        Separator(): [0.0],
        "studio_garden_4k.exr": [119.0, 160.2, -158.7, -118.9, 69.4, 89.0],
        "chinese_garden_4k.exr": [0.0, -164.7, -115.6, -82.5],
        "pond_4k.exr": [0.0, 29.1, 88.8, 148.5],
    },
    "BEACH": {
        "spiaggia_di_mondello_8k.exr": [11.6, 57.7, 91.9, 119.6, 149.3, 173.5, -149.7, -94.5, -52.4, -20.8],
        "alkantstrand_radio_station_2k.exr": [0.0],
        Separator(): [0.0],
        "fransmanshoek_hill_2k.exr": [-26.6],
        "jongersfontein_rocks_2_2k.exr": [159.0],
        Separator(): [0.0],
        "lighthouse_top_2k.exr": [0.0],
        "st_blaize_cafe_01_2k.exr": [0.0],
        "st_blaize_cafe_02_2k.exr": [0.0],
    },
    "SOFT OUTSIDE": {
        "cannon_8k.exr": [0.0],
        "venice_sunset_8k.exr": [-90.0],
        "snowy_forest_8k.exr": [0.0],
        Separator(): [0.0],
        "historic_cloister_passage_8k.exr": [0.0],
        "pool_4k.exr": [-115.0],
        Separator(): [0.0],
        "urban_street_01_4k.exr": [50.1],
        "urban_alley_01_4k.exr": [-98.7],
        "venetian_crossroads_4k.exr": [-102.0, -29.2, 10.5, 46.56, 146.9],
        "cobblestone_street_night_2k.exr": [-74.6],
        "red_wall_4k.exr": [60.0],
    },
})


def _update_denendencies():
    def update_driver(obj):
        try:
            for fc in obj.animation_data.drivers:
                fc.driver.expression = fc.driver.expression
        except:
            pass
    for obj in bpy.data.objects:
        update_driver(obj)


class GodClass:

    @classmethod
    def _create_class(cls, execute: Callable[[], None]):
        snakecase_name = execute.__name__

        ret = type(snakecase_name, (bpy.types.Operator,), {})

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
        bpy.context.space_data.shading.type = 'RENDERED'
        bpy.context.scene.view_settings.view_transform = 'Standard'

    @classmethod
    def pick_engine_eevee(cls):
        bpy.context.scene.render.engine = "BLENDER_EEVEE"
        cls._update_after_engine_change()
        bpy.context.space_data.shading.type = 'RENDERED'
        bpy.context.scene.view_settings.view_transform = 'AgX'

    @classmethod
    def pick_engine_cycles(cls):
        bpy.context.scene.render.engine = "CYCLES"
        cls._update_after_engine_change()
        bpy.context.space_data.shading.type = 'RENDERED'
        bpy.context.scene.view_settings.view_transform = 'AgX'

    @classmethod
    def reset_light_rotation(cls):
        light = bpy.context.space_data.shading.studio_light
        rotation = math.radians(ROTATIONS[light][0])
        bpy.context.space_data.shading.studiolight_rotate_z = rotation

    @classmethod
    def next_light_rotation(cls):
        handle = bpy.context.space_data.shading
        all_rotations = ROTATIONS[handle.studio_light]
        current = math.degrees(handle.studiolight_rotate_z)

        rotations = list(filter(lambda i: i > current+1, all_rotations))
        picked = min(rotations) if rotations else min(all_rotations)
        handle.studiolight_rotate_z = math.radians(picked)

    @classmethod
    def previous_light_rotation(cls):
        handle = bpy.context.space_data.shading
        all_rotations = ROTATIONS[handle.studio_light]
        current = math.degrees(handle.studiolight_rotate_z)

        rotations = list(filter(lambda i: i < current-1, all_rotations))
        picked = max(rotations) if rotations else max(all_rotations)
        handle.studiolight_rotate_z = math.radians(picked)

    @classmethod
    def return_classes(cls):
        return [
            cls._create_class(cls.pick_engine_workbench),
            cls._create_class(cls.pick_engine_eevee),
            cls._create_class(cls.pick_engine_cycles),
            cls._create_class(cls.reset_light_rotation),
            cls._create_class(cls.next_light_rotation),
            cls._create_class(cls.previous_light_rotation),
            cls._create_class(cls.toggle_quality)]


def register_light_property():
    def create_menu_entry(name: str, count: int):
        words = name.split("_")[:-1:]
        display_name = " ".join([word.capitalize() for word in words])
        icon_id = bpy.context.preferences.studio_lights[name]
        return (
            name,
            display_name,
            name,
            bpy.types.UILayout.icon(icon_id),
            count)

    def get_lights(scene, context):
        fetched_lights = []
        for full_path in bpy.context.preferences.studio_lights:
            if full_path.type == 'WORLD':
                fetched_lights.append(str(Path(full_path.name)))

        items = []
        c = count()
        for group, lights in ROTATIONS.grouped_rotations.items():
            items.append(("", group, group))
            for light in lights.keys():
                if isinstance(light, Separator):
                    items.append(None)
                    continue
                if light in fetched_lights:
                    items.append(create_menu_entry(light, next(c)))

        unassigned = []
        for light in fetched_lights:
            if light not in ROTATIONS.rotations:
                unassigned.append(create_menu_entry(light, next(c)))
        if unassigned:
            items.append(("", "UNASSIGNED", "UNASSIGNED"))
            items.extend(unassigned)

        return items

    def get_biggest_area(workspace, type):
        max_size = 0
        next_area = None
        for screen in workspace.screens:
            for window in bpy.context.window_manager.windows:
                if window.screen != screen:
                    continue
            for area in screen.areas:
                if area.type == type:
                    size = area.width * area.height
                    if size > max_size:
                        next_area = area
                        max_size = size
        return next_area

    def on_update(self, context):
        area = get_biggest_area(bpy.context.workspace, "VIEW_3D")
        for space in area.spaces:
            if space.type == 'VIEW_3D':
                space.shading.studio_light = bpy.context.scene.studio_light
                GodClass.reset_light_rotation()

    bpy.types.Scene.studio_light = bpy.props.EnumProperty(
        name="StudioLight",
        description="Studio Light",
        items=get_lights,
        update=on_update)


# ------------------------------------------------------------------------
#    Panel in Object Mode
# ------------------------------------------------------------------------

class UI(bpy.types.Panel):
    bl_idname = "SCENE_CORE_SETTINGS"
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
        col.prop(context.scene, "studio_light", text="Light")

        split = col.split(factor=0.6)
        split.prop(bpy.context.space_data.shading, 'studiolight_rotate_z')
        subrow = split.row(align=True)
        subrow.operator(f"object.previous_light_rotation",
                        text="", icon="TRIA_LEFT")
        subrow.operator(f"object.reset_light_rotation", text="Reset")
        subrow.operator(f"object.next_light_rotation",
                        text="", icon="TRIA_RIGHT")
        col.prop(bpy.data.scenes["Scene"].render, 'preview_pixel_size')
        col.prop(bpy.data.scenes["Scene"].render, 'simplify_subdivision')

        col = layout.column(align=True)
        row = col.row(align=True)
        row.operator(f"object.pick_engine_workbench", text="Workbench")
        row.operator(f"object.pick_engine_eevee", text="EEVEE")
        row.operator(f"object.pick_engine_cycles", text="Cycles")
        col.operator(f"object.toggle_quality", text="Toggle Quality")


# NOTE this pie menu must have a keymap assigned to it

# Go to preferences > Keymap > 3D View > 3D View (Global)
# Add new keymap at the bottom of the section
# `wm.call_menu_pie` in the first box
# `VIEW_3D_EnginePie` in the second box

class VIEW_3D_EnginePie(bpy.types.Menu):
    bl_idname = "VIEW_3D_EnginePie"
    bl_label = "Engine"

    def draw(self, context):
        layout = self.layout

        pie = layout.menu_pie()
        pie.operator("object.pick_engine_eevee", text="EEVEE")
        pie.operator("object.pick_engine_cycles", text="Cycles")
        pie.operator("object.pick_engine_workbench", text="Workbench")


registered_classes = []


def register():
    bpy.utils.register_class(UI)
    bpy.utils.register_class(VIEW_3D_EnginePie)
    register_light_property()
    for operator in GodClass.return_classes():
        bpy.utils.register_class(operator)
        registered_classes.append(operator)


def unregister():
    bpy.utils.unregister_class(UI)
    bpy.utils.unregister_class(VIEW_3D_EnginePie)
    del bpy.types.Scene.studio_light
    for operator in registered_classes:
        bpy.utils.unregister_class(operator)


if __name__ == "__main__":
    register()
