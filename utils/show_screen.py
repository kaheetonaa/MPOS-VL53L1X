#http://10.250.42.227:7890/screenshot.bmp
import matplotlib.animation as animation
import matplotlib.pyplot as plt
from skimage import io


# initial data
URL='http://10.250.42.227:7890/screenshot.bmp'
image = io.imread(URL)
fig, ax = plt.subplots()
im=ax.imshow(image,animated=True)
def updatefig(frame):
    try:
        im.set_array(io.imread(URL))
    except Exception as e:
        print("fetch failed:", e)   # keep the last good frame
    return [im]

ani = animation.FuncAnimation(fig, updatefig, interval=500,
                              blit=True, cache_frame_data=False)
plt.show()
