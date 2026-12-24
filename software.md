# 硬件课工具选择与容量预算

**当前决定　先不安装硬件工具。** 第一课只要 [PDF 讲义](Hardware.pdf)、纸和直尺。计算实验册使用现有 Python 和 NumPy。后续选型以实物性能、原生文件协作、可重复验证和 AI 自动化为先。软件费用只在技术方案都可行时比较。

## 机器与环境核对

2026-12-23 只读检查。Windows 11 x64，Core Ultra 9 275HX，RTX 5080 Laptop GPU。系统可见物理内存 31.4 GiB，检查时可用 13.8 GiB。C 盘空余 48.5 GiB，D 盘空余 116.8 GiB。可用量会随应用和文件改变。

- 已有 VS Code、Python 和 Jupyter 扩展、Git、Anaconda Python 3.12.7、JupyterLab 4.2.5。已导入 NumPy 1.26.4、SciPy 1.13.1、pandas 2.2.2、Matplotlib 3.9.2。
- 当前解释器未找到 serial 模块。常规安装记录与命令搜索未发现 KiCad、FreeCAD 或 Arduino IDE。未扫描整盘，独立便携版可能遗漏。
- 课程不要求独显、CUDA、虚拟机或 WSL。日常预算按小型装配、两层接口板、短时采样数据估算。运行内存为课程应用增量，不含系统与同时运行的其他项目。

## 课程主线与真实项目选型

本课默认做可穿戴关节传感器、低压两层接口板和桌面夹具。接手 FREE Lab 现有项目时，先核对原生文件格式、固件构建方式、实际控制板和实验室授权。尚未确认组内使用哪套软件。

| 工作 | 默认工具 | 用 AI 提效的任务与交付标准 |
|---|---|---|
| W1–2 电路与电源 | [LTspice](https://ltspice.analog.com/) | 用可读网表扫描阻值、电容与负载范围，交付极限工况、波形和节点实测对照。简单分压可先用计算册 |
| W3–4 嵌入式 | 沿用组内工程。STM32 选 [STM32CubeMX 与 STM32CubeIDE](https://www.st.com/en/development-tools/stm32cubeide.html)，ESP32 选 [ESP-IDF 与 VS Code](https://docs.espressif.com/projects/vscode-esp-idf-extension/en/latest/buildproject.html) | 生成带时间戳的驱动测试、构建脚本和故障日志。能从干净源码重建，实板核对调试口和时序。Arduino / PlatformIO 用于已有相应工程。无板先用 [Wokwi](https://docs.wokwi.com/) 练习数字协议 |
| W5–7 机械 | **SolidWorks 桌面版**，需要批量生成几何时加 [CadQuery](https://cadquery.readthedocs.io/en/latest/intro.html) | 零件、装配体、尺寸基准、干涉检查和工程图保留原生文件。优先用尺寸表或宏驱动同一模型。用 Python 生成试片系列时保留脚本，STEP 交换几何时不假设能还原参数历史 |
| W8–9 实验与控制 | 现有 Python、NumPy、SciPy、Jupyter、[pySerial](https://pypi.org/project/pyserial/)。若组内已有模型或需要模型化控制流程，再接 [MATLAB / Simulink](https://software.umich.edu/titles/matlab) | 处理原始日志、校准、辨识、生成回归报告。按实验轮次分开原始记录和派生指标 |
| W10–12 电子设计 | 自研板选 [KiCad 10](https://docs.kicad.org/10.0/en/cli/cli.html)。组内已有 Altium 工程、受控元件库或要求交付原生工程时用 [Altium Designer](https://www.altium.com/education/students) | KiCad CLI 能在每次改动后跑 ERC、DRC 并生成制造文件。人工复核封装、回流、连接器朝向和装配干涉。Altium 项目沿用原版工程、库与发布规范 |
| 进阶软体结构 | 优先评估 [Abaqus](https://software.umich.edu/titles/abaqus)，组内已有 [Ansys](https://software.umich.edu/titles/ansys-simulation-software) 模型则优先复用 | 面对大变形、超弹性和接触才上有限元。先用材料试验标定，再用独立载荷工况和网格收敛验证。刚性小支架先做手算和实测 |

**接口规则**　同一个零件只维护一份权威设计源。由 SolidWorks 设计时保留零件、装配体及工程图，由 CadQuery 生成时保留 Python 脚本。机械与电子之间交换 STEP、板框、孔位坐标和禁布区，双方统一原点和单位。每次改版都复核插头可达性、安装面与螺丝空间。[CadQuery 格式说明](https://cadquery.readthedocs.io/en/latest/importexport.html)

## SolidWorks 授权与使用场景

- **交大**　[学生创新中心](https://www.si.sjtu.edu.cn/content/lab-detail-info?menuIds=2%2C7%2C12&params=a7f96fb4cf1544b9a0a517c632d5955e) 曾把 SolidWorks 列入全校工程软件服务。入口为[交大工程软件授权平台](https://lic.sjtu.edu.cn/Default/index)。旧资料列为在线授权版。当前版本、费用、个人电脑激活、境外使用及研究权限均待核实。[网络信息中心软件目录](https://software.sjtu.edu.cn/List/rjlb) 是另一份清单，查阅时未列 SolidWorks。
- **个人自学**　[官方学生标准版](https://www.solidworks.com/zh-hans/product/students/design-standard) 为符合条件的学生提供一年免费使用，具体资格以注册页为准。[免费学生版注册条款](https://www.solidworks.com/product/students/design-standard-form) 明确限定教育用途，排除研究及商业应用。仅用于独立教学练习，不能直接用它设计 FREE Lab 研究部件或拟商业化产品。
- **UMich 研究**　[CAEN 机房](https://software.umich.edu/titles/solidworks) 提供教育与研究两类许可。涉及产生知识产权的应用研究，按学校说明选择 Research 许可，并确认组内项目适用。将来创业时需要另核对商业授权和文件使用条件。模拟、EDA 工具也须分别确认许可。

## 容量预算与决策顺序

官方列出的整机配置、软件工作集和磁盘预留含义不同。下表的运行内存为单个工具在小项目中的**估算增量**，磁盘为建议规划量，均未在本机安装实测。

| 阶段 | 运行内存估算 | 磁盘规划 | 何时决定 |
|---|---|---|---|
| 现有 Python 与浏览器 | 1–2 GB | 新软件 0 | 现在可学。pySerial 在接实板时按需添加 |
| LTspice | 约 0.5–2 GB | 约 2 GB | 需要参数扫描与瞬态分析时 |
| 一套 MCU 工具链 | 约 1–4 GB | 约 5–10 GB | 确认型号、板级支持包及调试器后选一套 |
| SolidWorks 桌面版 | 约 3–8 GB，小装配 | 暂留 30–40 GB | 先确认许可。只用 CAEN 机房则本机无需安装。具体磁盘以安装管理器所选组件为准 |
| CadQuery 独立环境 | 约 1–3 GB | 约 2–4 GB | 需要批量几何变体时再加 |
| KiCad | 约 1–3 GB | 10 GB | 原理图与画板阶段 |
| Abaqus、MATLAB、Altium | 按模型与版本评估 | 不计入本轮 | 优先检查学校和实验室已有环境。确认需要本地部署后单独估算 |

**主线预算**　若本机部署 LTspice、一个 MCU 工具链、SolidWorks 和 KiCad，建议留 47–62 GB，加上安装临时文件及项目数据，D 盘可按 70–80 GB 规划。若 SolidWorks 用机房，前三类本机任务中的电路仿真、固件开发和画板合计约 17–22 GB。以上均不含可选的 CadQuery、大型求解器或其他工具。C 盘仍需留系统缓存余量，旧版 20 GB 总预算不适用于本机部署 SolidWorks 的方案。

[SolidWorks 整机要求](https://www.solidworks.com/support/system-requirements) 列出 RAM 16 GB、推荐 32 GB，显卡和驱动另查认证。当前内存达到推荐档，未验证这台笔记本的显卡及驱动认证。[KiCad 系统要求](https://www.kicad.org/help/system-requirements/) 列出磁盘最多 10 GB。对于大装配与非线性仿真，需根据模型另行估算峰值资源。

## 今后若决定配置，怎样才算成功

1. 用 Python 运行计算册并核对示例。串口阶段用序号检查漏帧、重复帧和时间间隔。
2. 用 LTspice 对两个 10 kΩ 电阻做 3.3 V 分压仿真，给下臂并联一只 10 kΩ，前后中点电压应为 1.65 V 和 1.10 V。
3. 用 SolidWorks 修改支架板宽、重建装配和工程图，再导出 STEP 并复量孔距。批量试片需验证每个变体的尺寸。
4. 用匹配的工具链编译最小固件，接实板后检查串口和身份寄存器。编译成功只验证了构建。
5. 用 KiCad 导出 ERC、DRC、Gerber、钻孔和 BOM，独立查看制造文件并与机械图叠合。

[回课程主页](README.md)
