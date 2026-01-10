from PIL import Image
from collections import deque

def bfs(image_data, width, height, x, y, white, visited):
    queue = deque([(x, y)])
    reached_boundary = False
    component = []

    while queue:
        cx, cy = queue.popleft()
        if (cx, cy) in visited:
            continue
        visited.add((cx, cy))
        component.append((cx, cy))

        if cx == 0 or cx == width - 1 or cy == 0 or cy == height - 1:
            reached_boundary = True

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < width and 0 <= ny < height and (nx, ny) not in visited:
                neighbor_pixel = image_data[nx, ny]
                if neighbor_pixel[:3] == white[:3]:
                    queue.append((nx, ny))

    return component, reached_boundary

# 打开图片
img = Image.open('/home/root/water-vue/water_theme-master/public/2.png').convert("RGBA")

# 获取图片的宽度和高度
width, height = img.size

# 获取图片的像素数据
image_data = img.load()

# 定义白色的RGBA值
white = (255, 255, 255, 255)

# 创建一个新的图片对象，用于存储修改后的像素数据
new_img = Image.new("RGBA", img.size)
new_image_data = new_img.load()

# 标记访问过的像素
visited = set()

# 遍历图片的每一个像素
for x in range(width):
    for y in range(height):
        if (x, y) not in visited:
            current_pixel = image_data[x, y]
            # if current_pixel[:3] == white[:3]  :
            if current_pixel[:3] != ( 19, 148, 215)  :
                component, reached_boundary = bfs(image_data, width, height, x, y, white, visited)
                if reached_boundary:
                    for px, py in component:
                        new_image_data[px, py] = (255, 255, 255, 0)  # 将白色像素设置为透明
                else:
                    for px, py in component:
                        new_image_data[px, py] = image_data[px, py]
            else:
                print(current_pixel)
                new_image_data[x, y] = current_pixel

# 保存修改后的图片
new_img.save('/home/root/water-vue/water_theme-master/public/2_.png')

print("处理完成，图片保存成功。")