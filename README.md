# DevOps 测试项目 - Python 计算器

这是一个用于测试 DevOps CI/CD 流程的简单 Python 计算器应用。

## 📋 项目简介

本项目包含基本的数学运算功能：
- ➕ 加法
- ➖ 减法
- ✖️ 乘法
- ➗ 除法
- 🔢 幂运算

## 🚀 快速开始

### 运行应用

```bash
python app.py
```

### 运行测试

```bash
python test_app.py
```

或使用 pytest：

```bash
pytest test_app.py -v
```

## 📦 项目结构

```
devops-test-project/
├── app.py              # 主应用程序
├── test_app.py         # 单元测试
├── requirements.txt    # Python 依赖
├── .gitignore         # Git 忽略文件
└── README.md          # 项目说明
```

## 🧪 测试说明

项目包含完整的单元测试，覆盖所有功能：
- ✅ 加法测试
- ✅ 减法测试
- ✅ 乘法测试
- ✅ 除法测试
- ✅ 除以零异常测试
- ✅ 幂运算测试

## 🔧 技术栈

- **语言**：Python 3.x
- **测试框架**：unittest
- **依赖管理**：pip

## 📝 使用示例

```python
from app import add, subtract, multiply, divide, power

# 加法
result = add(2, 3)      # 返回 5

# 减法
result = subtract(5, 3)  # 返回 2

# 乘法
result = multiply(4, 3)  # 返回 12

# 除法
result = divide(10, 2)   # 返回 5.0

# 幂运算
result = power(2, 3)     # 返回 8
```

## 🎯 用途

本项目主要用于：
1. **CI/CD 流程测试**：验证持续集成和持续部署配置
2. **Jenkins 构建测试**：测试 Jenkins 自动化构建
3. **单元测试演示**：展示 Python 单元测试最佳实践
4. **DevOps 平台演示**：作为 DevOps 管理平台的示例项目

## 🔄 CI/CD 集成

本项目可以轻松集成到各种 CI/CD 工具中：

### Jenkins 示例

```groovy
pipeline {
    agent any
    stages {
        stage('测试') {
            steps {
                sh 'python test_app.py'
            }
        }
        stage('运行') {
            steps {
                sh 'python app.py'
            }
        }
    }
}
```

### GitHub Actions 示例

```yaml
name: CI
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.x'
      - name: Run tests
        run: python test_app.py
```

## 📄 许可证

MIT License

## 👥 作者

DevOps 平台开发团队

---

**注意**：这是一个教学示例项目，用于演示 DevOps 流程，不适用于生产环境。
