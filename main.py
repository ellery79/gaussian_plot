import numpy as np
import matplotlib.pyplot as plt

# 1. 準備數據
# 建立 x 的範圍，從 -3 到 3，取 500 個點以保證曲線平滑
x = np.linspace(-3.5, 3.5, 500)
# 計算對應的 y 值
y = np.exp(-x**2)

# 2. 設定畫布大小
plt.figure(figsize=(10, 6))

# 3. 繪製主曲線 (Gaussian Function)
plt.plot(x, y, label=r'$y = e^{-x^2}$', color='blue', linewidth=2)

# 4. 繪製漸近線 (Asymptote y=0)
# 使用灰色虛線表示，alpha 設定透明度
plt.axhline(0, color='gray', linestyle='--', linewidth=1, label='Asymptote ($y=0$)')

# 5. 標記極大值 (Local Max)
# 座標 (0, 1)
plt.scatter([0], [1], color='red', zorder=5)
plt.text(0, 1.02, 'Max (0, 1)', ha='center', fontsize=10, color='red')

# 6. 標記拐點 (Points of Inflection)
# 計算拐點的數值
inf_x_val = 1 / np.sqrt(2)  # 約 0.707
inf_y_val = np.exp(-0.5)    # 約 0.606

inf_x = [-inf_x_val, inf_x_val]
inf_y = [inf_y_val, inf_y_val]

plt.scatter(inf_x, inf_y, color='green', zorder=5)
# 在圖上標註文字
plt.text(-inf_x_val, inf_y_val + 0.05, r'POI $(-\frac{1}{\sqrt{2}}, e^{-0.5})$', ha='center', fontsize=9, color='green')
plt.text(inf_x_val, inf_y_val + 0.05, r'POI $(\frac{1}{\sqrt{2}}, e^{-0.5})$', ha='center', fontsize=9, color='green')

# 7. 設定座標軸顯示範圍
# 這裡我特意把 y 軸下限設為 -0.2，這樣你就能清楚看到曲線和 x 軸之間有空隙，不會「碰」在一起
plt.ylim(-0.2, 1.2)
plt.xlim(-3.5, 3.5)

# 8. 加入標籤、標題與格線
plt.title(r'Curve Sketching of $y = e^{-x^2}$', fontsize=14)
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend()

# 9. 顯示圖形
# plt.show()

# 儲存圖片到同一目錄下，檔名為 gaussian_curve.png
plt.savefig('gaussian_curve.png')
print("圖表已儲存為 gaussian_curve.png，請在檔案瀏覽器中打開它。")
