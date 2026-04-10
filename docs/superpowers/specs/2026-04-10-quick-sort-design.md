# 快速排序设计文档

**日期：** 2026-04-10  
**状态：** 已批准

## 概述

在现有 `bubble_sort.py` 旁新增 `quick_sort.py`，实现基于 Lomuto 分区法的快速排序算法，风格与现有代码保持一致。

## 架构

新建独立文件 `quick_sort.py`，包含以下函数：

| 函数 | 说明 |
|------|------|
| `quick_sort(arr)` | 公开接口，接受列表，返回排序后的新列表（不修改原数组） |
| `_partition(arr, low, high)` | 内部辅助，Lomuto 分区法，以 `arr[high]` 为 pivot，返回 pivot 最终索引 |
| `_quick_sort_recursive(arr, low, high)` | 内部递归函数，原地排序子数组 |
| `test_quick_sort()` | 内置测试，使用与冒泡排序相同的测试用例，断言结果一致 |

## 算法细节

**Lomuto 分区：**
- pivot = `arr[high]`
- 用指针 `i` 跟踪小于 pivot 的区域右边界
- 遍历 `low` 到 `high-1`，遇到小于 pivot 的元素则 `i++` 并交换
- 最后将 pivot 放到正确位置，返回其索引

**时间复杂度：** 平均 O(n log n)，最差 O(n²)（已排序数组）  
**空间复杂度：** O(log n)（递归调用栈）

## 代码风格

- 中文注释，与 `bubble_sort.py` 一致
- `__main__` 块调用 `test_quick_sort()` 并附示例使用
- 测试用例包含：普通数组、已排序、逆序、单元素、空数组
