# -*- coding: utf-8 -*-
"""任务1.3：AI代码程序 —— 模拟神经网络训练数据的多项式拟合"""
import matplotlib
matplotlib.use('Agg')  # 命令行无界面运行时使用非交互后端，保证图片正常保存

import numpy as np
import matplotlib.pyplot as plt

# 中文显示设置（避免图中中文乱码）
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 创建一个简单的神经网络模拟数据
print("生成模拟的神经网络训练数据...")
x = np.linspace(0, 10, 100)  # 100个点
y = np.sin(x) + np.random.normal(0, 0.1, 100)  # 带噪声的正弦波

# 简单的线性拟合（模拟机器学习）
coefficients = np.polyfit(x, y, 3)  # 3次多项式拟合
poly = np.poly1d(coefficients)
y_fit = poly(x)

# 绘制结果
plt.figure(figsize=(10, 6))
plt.scatter(x, y, alpha=0.5, label='原始数据 (带噪声)')
plt.plot(x, y_fit, 'r-', linewidth=2, label='AI拟合曲线')
plt.xlabel('训练步数')
plt.ylabel('准确率')
plt.title('模拟：神经网络训练过程')
plt.legend()
plt.grid(True)
plt.savefig('first_ai_plot.png')  # 保存图片
# plt.show()  # 命令行运行时注释掉交互窗口，PyCharm 中可取消注释查看

print(f"拟合多项式: {poly}")
print("图像已保存为 'first_ai_plot.png'")
print("恭喜！你已经完成了第一个AI相关的数据处理！")
