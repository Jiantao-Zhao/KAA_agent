# Kinetic Absorption Analysis (KAA) Agent Framework

## 1. 简介 (Introduction)
**Kinetic Absorption Analysis (KAA)** 是一个专为化学与生物催化反应设计的 AI 智能体技能（Skill）。其主要目的是处理连续监测的紫外-可见（UV-Vis）光谱数据，通过自动化的高通量波长扫描，寻找信号最平稳、信噪比最佳的客观波长区间，从而进行高可靠性的反应动力学拟合与速率常数（Kcat/Kuncat）计算。

## 2. 核心功能 (Core Features)
- **智能波长寻优 (Wavelength Scanning)**：自动扫描用户指定的波段范围，排查超量程（Overflow）与低信噪比点，寻找 $k_{cat}/k_{uncat}$ 倍数关系最稳定（即方差最小）的波长平台区（Plateau）。
- **全景光谱演化 (Overlay Evolution)**：将连续时间内的全光谱数据叠加并使用颜色梯度映射，直观展示反应进程中特定吸收峰的生成与消耗。
- **自定义动力学拟合 (Kinetic Fitting)**：支持零级、一级、二级等多种反应动力学模型的自动拟合，提取速率常数。
- **催化效能评估 (Catalytic Evaluation)**：自动识别空白对照与基准（Uncat），并输出精确的 $k_{cat} / k_{uncat}$ 增强倍数。

## 3. 使用方法 (Workflow & Usage)

本框架采用 **任务驱动 (Task-Driven)** 模式，完美适配 Gemini CLI 或 Claude Code。

### 步骤 1: 启动 AI 助手
打开您的终端，启动 **Gemini CLI** 或 **Claude Code** 并导航至您的数据目录。

### 步骤 2: 编写 TASK.md
在数据目录下创建一个 `TASK.md` 文件，明确、结构化地描述您的实验需求。请务必包含以下关键信息：

```markdown
# TASK.md 模板示例

**1. 依赖软件包 (Reusable Packages):**
请使用当前目录下的 `kaa_toolkit.py`，或调用 `pandas`, `numpy`, `scipy.optimize`, `matplotlib`。

**2. 测试的波长范围 (Wavelength Range):**
请扫描 320 nm 到 350 nm。

**3. 样品个数与组别 (Samples & Groups):**
- 总计 6 个孔 (A1 - A6)。
- A6 是空白对照 (Blank)。
- A1 是无催化剂组 (Uncat)。
- A2, A3 是 1x 催化剂组。
- A4, A5 是 2x 催化剂组。

**4. 反应级数 (Reaction Order):**
本实验为二级反应 (Second-order kinetics)，请使用方程：Abs(t) = Abs0 + dAbs * (k't / (1 + k't))。

**5. 智能体任务指令:**
请执行 KAA 工作流，寻找最佳波长，并输出 4 张规定的图表及最终的 Kcat/Kuncat 数值。
```

### 步骤 3: 运行指令
在终端中输入：
`> 根据 TASK.md 的要求，执行 Kinetic Absorption Analysis。`

## 4. 智能体标准输出 (Expected Outputs)
遵循此框架的智能体将被强制要求连续输出以下四项内容：
1. **Overlay 演化图**: 紫外-可见吸收光谱随时间变化的整体叠加图（颜色代表时间）。
2. **单点吸收曲线**: 在所选定的“最稳定波长”下，吸收值随时间的变化曲线。
3. **动力学拟合图**: 带有数学模型拟合线的动力学曲线，并附带计算出的拟合参数。
4. **效能对比报告**: 控制台输出或文本表格，展示选定波长、测定原因、各组 $k$ 值以及 $k_{cat}/k_{uncat}$ 比例。

## 5. 适用范围
- 连续紫外/可见光谱监测数据（如 Tecan 酶标仪、Agilent 等导出的时序矩阵数据）。
- 均相催化反应、酶促反应、光化学降解等需要确定准确反应速率的实验。
