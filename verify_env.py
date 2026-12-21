# -*- coding: utf-8 -*-
"""任务1.3 验证脚本：验证环境配置"""
def verify_installation():
    import sys
    import numpy as np

    print("环境验证报告")
    print("Python版本:", sys.version[:5])
    print("NumPy版本:", np.__version__)

    # 测试基础功能
    arr = np.array([1, 2, 3, 4, 5])
    print(f"测试数组: {arr}")
    print(f"平均值: {arr.mean():.2f}")
    print("✓ 所有环境配置正确！")
    return True

if __name__ == "__main__":
    verify_installation()
