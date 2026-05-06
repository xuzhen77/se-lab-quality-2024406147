# before.py
"""
# 代码坏味道 & 静态缺陷演示
"""

# -----------------------------------------------------------------------
# 1. 未使用的变量 (S1128: Unused import / unused variables)
# -----------------------------------------------------------------------
unused = "this is never used"                       # 🔴 未使用的变量


# -----------------------------------------------------------------------
# 2. 重复代码 (Duplicated Code / Long Method)
# -----------------------------------------------------------------------
def calculate_area_rectangle(length, width):
    """计算矩形面积（平方米）"""
    if length <= 0 or width <= 0:
        return 0
    return length * width


def calculate_area_square(side):
    """计算正方形面积（平方米）"""
    if side <= 0:
        return 0
    return side * side


# 🔴 严重重复块：计算各种形状的面积后还有重复的边界与单位转换逻辑
def process_room_areas(rooms):
    """长方法：做了多件事，包含重复的分支与输出"""
    results = {}

    for room_name, room_info in rooms.items():
        shape_type = room_info.get('shape')
        try:
            if shape_type == 'rectangle':
                length = room_info.get('length', 0)
                width = room_info.get('width', 0)
                area = calculate_area_rectangle(length, width)

                # 🔴 魔法数字：将面积从平方英尺转换为平方米
                # 🔴 重复块与calculate_area_square处理逻辑几乎相同
                if area <= 0:
                    area = 0
                # 单位转换
                area *= 0.0929
            elif shape_type == 'square':
                side = room_info.get('side', 0)
                area = calculate_area_square(side)

                # 🔴 魔法数字 + 重复单元转换块
                if area <= 0:
                    area = 0
                area *= 0.0929
            else:
                area = -1

            results[room_name] = max(area, 0)

        except Exception:
            # 🔴 打印调试信息发到stdOut会使单元测试混乱，且这种捕获大范围的Exception并默默pass是一个坏习惯
            print(f"Error processing {room_name}")
            results[room_name] = 0

    # 模拟模拟重复的“输出”职责：这个函数不应该既处理核心逻辑又直接print
    for room_name, area in results.items():
        print(f"[OUT] Room '{room_name}' final area: {area:.2f} m²")

    return results


# -----------------------------------------------------------------------
# 3. 未使用的导入 (S1128: Unused import / dead code)
# -----------------------------------------------------------------------
# 假如去掉注释“import math”是没啥用的占位符，实际未使用
# import math

# -----------------------------------------------------------------------
def calculate_bounds(length, width):
    """计算矩形边界框的周长和面积（此函数与上面的calculate_area_rectangle功能重叠）"""
    # 🔴 又是重复逻辑
    if length <= 0 or width <= 0:
        return 0, 0
    perimeter = 2 * (length + width)
    area = length * width
    # 打印调试消息到stdout不是好的做法
    print(f"perimeter={perimeter}, area={area}")
    return area, perimeter


if __name__ == "__main__":
    rooms = {
        "living": {"shape": "rectangle", "length": 5.5, "width": 4.2},
        "kitchen": {"shape": "square", "side": 3.0, "side2": 3.0},
    }
    process_room_areas(rooms)
    some_val, some_perim = calculate_bounds(4.5, 3.2)
