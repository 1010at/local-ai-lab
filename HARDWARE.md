# 算力与硬件生态地图 / Hardware & compute ecosystem map

This file is a **public ecosystem map and contribution entry point**, not a benchmark report. It lists software stacks and what kind of help we need for each platform. None of the PC GPU, domestic/信创, MediaTek, or Apple entries below have been tested in this project. Our own measured results are in [RESEARCH.md](RESEARCH.md) and [VOICE.md](VOICE.md).
本文件是**公开生态地图与征集入口**，不是实测报告。下面 PC 显卡、信创、MediaTek、Apple 条目均未在本项目中实测；我们自己的测量结果在 [RESEARCH.md](RESEARCH.md) 和 [VOICE.md](VOICE.md)。

## 当前项目能接触到的设备 / What we can access now
- x86 CPU 主机：`b`（i5-10210U，无 NVIDIA GPU）、C340（4GB RAM）。
- Android：小米 Mi 5C（Surge S1）、华为 MatePad（Kirin 820）、小米 MIX Flip（Snapdragon 8 Gen 3, 2405CPX3DC）。
- **没有** NVIDIA/AMD/Intel 独立显卡、无摩尔线程/昇腾/海光/寒武纪/沐曦等卡、无 MediaTek 开发机、无 Apple 设备。
- 因此这些平台需要外部贡献者各自提供 Release / benchmark；我们不向任何人索取账号、远程桌面或私有资料。

## 1. PC 与外接加速器 / PC & discrete accelerators

| 平台 | 主要硬件 | 软件栈与常用入口 | 适合先做的事 | 我们能提供什么 |
|---|---|---|---|---|
| **NVIDIA** | GeForce / RTX / RTX PRO / data-center GPU | CUDA、TensorRT / TensorRT-LLM、NCCL；PyTorch/vLLM/llama.cpp 生态成熟 | LLM/ASR/TTS 推理与训练基准；CUDA 版本与模型转换 | 评测协议和模板；已有公开模型清单；没有本地 NVIDIA 卡 |
| **AMD** | Radeon GPU、Instinct GPU、Ryzen AI NPU | GPU：ROCm/HIP（按官方兼容表选择 Linux/Windows 与型号）；NPU：Ryzen AI 软件（XDNA NPU） | ROCm 兼容性/性能报告；Ollama/llama.cpp/vLLM 对比；Ryzen AI NPU 的 ONNX 模型 | 同上；不假定任意 AMD 卡都被 ROCm 支持 |
| **Intel** | Arc GPU、Core Ultra 的 CPU/iGPU/NPU | oneAPI、OpenVINO、IPEX-LLM（Windows/Linux 的 Intel GPU LLM 推理）、PyTorch XPU | OpenVINO INT8/FP16 量化；IPEX-LLM 的 llama.cpp/vLLM 后端；NPU 推理 | 同上；Intel CPU 侧可参照我们 x86 CPU 的测试方法 |
| **摩尔线程 Moore Threads** | MTT S 系列等 GPU | MUSA SDK（官方 5.1.0 发行说明可查）、Musify 迁移工具、MUSA-X 数学库；需要对应 GPU/驱动 | 把 CUDA 示例/llama.cpp/PyTorch 最小模型迁到 MUSA，记录支持版本和精度 | 公开指令、模型哈希和 benchmark 模板；没有 MTT 硬件 |

- 资料入口：NVIDIA CUDA 文档 <https://docs.nvidia.com/cuda/>，TensorRT-LLM <https://github.com/NVIDIA/TensorRT-LLM>；AMD ROCm 文档 <https://rocm.docs.amd.com/>，Ryzen AI 文档 <https://ryzenai.docs.amd.com/>；Intel OpenVINO <https://docs.openvino.ai/>，IPEX-LLM <https://github.com/intel/ipex-llm>；摩尔线程 MUSA SDK 5.1.0 发行说明 <https://docs.mthreads.com/musa-sdk/version-5.1.0/releasenote>。
- 提交时请写：GPU 型号、显存、驱动、SDK/ROCm/CUDA/MUSA 版本、模型 revision/量化方式、上下文长度、batch、冷/热启动、tokens/s 或实时率、峰值显存、功耗/温度。

## 2. 信创与国产算力 / Domestic & 信创 compute

| 平台 | 路线 | 公开软件栈/入口 | 典型方向 | 备注 |
|---|---|---|---|---|
| **华为昇腾 Ascend** | 昇腾 NPU / Atlas 卡与服务器、鲲鹏 CPU | CANN、MindSpore、MindIE（LLM/多模态推理，官方文档有文本生成及文生视频示例） | 推理迁移、MindIE 模型部署、昇腾 NPU 性能/精度报告 | 与 CUDA 栈不同，需按昇腾文档和模型适配表确认；我们无昇腾设备 |
| **海光 Hygon** | x86 CPU + DCU | DTK（海光深度计算工具包）/ ROCm 兼容路线 | 从 ROCm 迁移 DCU；x86 信创服务器推理 | “兼容”不等于无需修改，需报告实际版本/算子差异 |
| **寒武纪 Cambricon** | MLU 加速卡 | Neuware（PyTorch、vLLM 等框架的适配路径，需查对应版本） | LLM/ASR 推理移植与算子适配 | 需硬件与官方镜像；我们无设备 |
| **沐曦 MetaX** | 曦思/曦云 GPU | MXMACA (MACA) 软件栈；官方 3.3.0.X 技术报告称训练/推理兼容 PyTorch、BMTrain 等 | PyTorch 模型迁移、推理服务压测 | 查官方版本与模型支持清单；未实测 |
| **摩尔线程** | MTT GPU | MUSA（同 PC 表） | CUDA→MUSA 迁移、信创台式/服务器推理 | 同一平台在 PC/信创均可能出现 |
| **其他值得补查** | 壁仞 Biren（BR 系列）、天数智芯 Iluvatar 等 | 请贡献者补充官方 SDK 与硬件代际；本表暂不宣称具体性能 | 生态梳理、最小推理 demo、与主流栈的兼容性报告 | 需要官方链接与实际测试，不接受纯参数传闻 |
- 信创 OS/CPU 生态也应报告：UnionTech UOS、Kylin、openEuler、鲲鹏/飞腾 ARM CPU 等；重点不是“能不能启动”，而是**模型下载、依赖 wheel/容器、量化格式和库兼容**能否完整跑通。
- 资料入口：昇腾 CANN/MindIE 文档 <https://www.hiascend.com/>；MindIE SD 快速入门 <https://www.hiascend.com/document/detail/zh/mindie/300/quickstart/MindIE/26.0.0/quick_start_sd.md>；沐曦 MACA 3.3.0.X 技术报告 <https://www.metax-tech.com/ndetail/12532.html>；摩尔线程 MUSA <https://docs.mthreads.com/>。其他厂商链接请以贡献者提交时的官方页面为准。
- **本仓库不把“兼容 CUDA/ROCm”当作零修改可直接运行；所有平台都需要实际跑通证据。**

## 3. NPU 与边缘加速器选项 / NPU & edge accelerator options

下面都可以作为“低功耗本地 AI”的候选路线，但**每一款都需要模型转换、算子支持和实际测试**，不是插上就能跑任意模型。我们目前没有任何一项通过端到端验证。

| 选项 | 代表硬件 | 软件栈/入口 | 适合任务 | 我们的状态 / 征集 |
|---|---|---|---|---|
| **Qualcomm Hexagon NPU** | Snapdragon 8 Gen 3（MIX Flip），Snapdragon X 系列 PC | QNN / QAIRT、Qualcomm AI Hub、ONNX Runtime QNN EP、LiteRT/QNN delegate | 手机/PC 上的 LLM、ASR、视觉 | 仅做过 HTP 单投影微基准，未接入 App；欢迎端到端 demo |
| **MediaTek APU / NeuroPilot** | 天玑 Dimensity 手机 | 天玑 AI 开发套件 NeuroPilot、Android NNAPI/LiteRT | ASR、TTS、视觉、端侧 GenAI | 未测试；需要天玑机主和 NeuroPilot 编译结果 |
| **Huawei Kirin NPU (HiAI)** | Kirin 820 MatePad | HiAI、CANN/MindSpore 生态（手机侧以 HiAI 为主） | 手机端模型加速 | 仅调研/微基准；详见 [RESEARCH.md](RESEARCH.md) |
| **Apple Neural Engine** | iPhone/iPad A 系列、Mac/iPad Apple silicon | Core ML；Apple silicon 研究还可用 MLX | iOS/macOS LLM、ASR、视觉 | 未测试；需要 Apple 设备与 Xcode/Core ML 转换经验 |
| **Apple Metal (GPU)** | Apple silicon / A 系列 GPU | Metal、Metal Performance Shaders（MPS）、MLX（Apple silicon）、PyTorch MPS 后端 | GPU 推理/训练、视频与图像处理、自定义 kernel | 未测试；**Metal 是 GPU 计算 API，不是 NPU**；需要 macOS/iOS 开发者贡献 |
| **Intel NPU** | Core Ultra 等带 NPU 的 PC | OpenVINO、Intel NPU 插件、ONNX Runtime OpenVINO EP | PC 本地 AI、视频会议、语音、视觉 | 未测试；PC 侧可从 OpenVINO 示例开始 |
| **AMD Ryzen AI NPU** | Ryzen AI / XDNA、XDNA 2 的 PC | Ryzen AI 软件、ONNX Runtime/Vitis AI EP | PC 本地 NPU 推理 | 未测试；需确认具体代际与支持模型列表 |
| **Samsung Exynos NPU** | Exynos 手机 SoC | Samsung Neural SDK、LiteRT 的 Samsung 编译插件（具体版本需核对） | 手机端视觉/生成模型 | 未测试；需要对应 Exynos 机主 |
| **Google Tensor NPU** | Pixel 的 Tensor SoC | Android AI Edge / LiteRT、NNAPI、设备特定路径 | 手机端视觉/语音/GenAI | 未测试；访问权限随设备/Android 版本变化 |
| **Rockchip NPU** | RK3588、RK3576、RV1106 等 | RKNN-Toolkit2 转换 + RKNN Runtime（Linux/Android） | SBC 上的视觉、语音、检测 | 未测试；性价比高，适合低功耗开发板贡献者 |
| **Horizon Robotics BPU** | 旭日 X3/X5、征程系列 | RDK / OpenExplorer / Horizon 工具链 | 机器人、边缘视觉、低功耗推理 | 未测试；需要 RDK 板卡与模型转换经验 |
| **Hailo** | Hailo-8 / Hailo-10H 等 | HailoRT、Dataflow Compiler；可接主机/边缘设备 | 视觉、检测、部分生成模型 | 未测试；需要 Hailo 套件/芯片和编译支持 |
| **NVIDIA Jetson** | Orin / Thor 等 | JetPack、TensorRT、DLA；CUDA 也在同一平台 | 机器人、边缘 LLM/视觉 | 未测试；属于边缘加速平台，不是单颗 NPU 手机芯片 |
| **Google Coral Edge TPU** | USB / M.2 Coral 加速器 | Edge TPU Compiler、TensorFlow Lite | 量化视觉模型、低功耗边缘推理 | 未测试；生态较老，适合作为可复现入门实验 |
| **Arm Ethos-U** | Ethos-U55 / U65 / U85 等嵌入式 NPU | Vela 编译器、CMSIS-NN / Arm 工具链 | MCU 级传感器、唤醒词、轻量视觉 | 未测试；需要嵌入式开发和量化模型 |
| **MCU/MPU NPU** | NXP eIQ Neutron、ST STM32N6、Renesas DRP-AI 等 | 各厂商 SDK / 模型转换器 | 超低功耗传感器、TinyML | 未测试；适合嵌入式贡献者选一个小模型做 demo |

- 资料入口：Qualcomm AI Hub <https://aihub.qualcomm.com/>；MediaTek NeuroPilot <https://developer.mediatek.com/ai>；Apple Core ML <https://developer.apple.com/coreml/>；OpenVINO <https://docs.openvino.ai/>；AMD Ryzen AI <https://ryzenai.docs.amd.com/>；Rockchip RKNN-Toolkit2 <https://github.com/airockchip/rknn-toolkit2>；Horizon RDK <https://developer.d-robotics.cc/>；Hailo 文档 <https://hailo.ai/docs/>；TensorRT DLA <https://docs.nvidia.com/deeplearning/tensorrt/latest/inference-library/work-with-dla.html>；Coral Edge TPU <https://coral.ai/docs/edgetpu/>；Arm Ethos-U / Vela 请以 Arm 官方页面为准。
- NPU 结果必须包含：SoC/加速器型号、驱动与运行时版本、模型转换/量化方式、算子回退到 CPU 的情况、batch、耗时、峰值内存、温度/功耗、精度对比。
- 只报告真实测过的模型；不能因为模型能转换或能加载，就声称支持或性能达标。

## 4. 移动端 SoC / Mobile platforms

| 平台 | 算力单元 | 软件栈/入口 | 我们需要的结果 |
|---|---|---|---|
| **联发科 MediaTek（天玑 Dimensity）** | 天玑 SoC 集成 CPU/GPU/NPU（APU）；IoT 有 Genio 平台 | 天玑 AI 开发套件 **NeuroPilot**（工具、API、文档）；NeuroPilot-Micro 面向 MCU；Android 可由 NNAPI/LiteRT 等接入 | 具体天玑型号、Android 版本、NeuroPilot 版本、LLM/ASR/图像模型的延迟/内存/温度；不能把“NPU 存在”当作模型已加速 |
| **Apple** | iPhone/iPad A 系列、Mac/iPad 的 Apple silicon（CPU/GPU/Neural Engine，统一内存） | Core ML（在 Neural Engine/GPU/CPU 上部署）；Apple silicon 上可用 MLX / Metal (MPS) 做研究与推理 | 具体芯片型号、macOS/iOS 版本、Core ML/MLX 版本、模型转换和量化、tokens/s、峰值内存、发热；未验证 App 分发路径 |
| **高通 Snapdragon** | Hexagon NPU / Adreno GPU | 已在 [RESEARCH.md](RESEARCH.md) 记录 QNN HTP 微基准；不是端到端 App 功能 | 端到端模型接入、QNN/ONNX/LiteRT 的兼容性与性能报告 |
| **华为 Kirin** | NPU (HiAI)、Mali GPU | 已在 [RESEARCH.md](RESEARCH.md) 记录 HiAI 调研；非 App 可用功能 | HiAI `.om` 转换、NPU 混合推理测试、与 CPU 基线对比 |

- MediaTek 官方入口：<https://developer.mediatek.com/ai>；NeuroPilot 文档 <https://neuropilot.mediatek.com/resources/public/2.0/en/docs/npu_introduction>；Apple Core ML <https://developer.apple.com/coreml/>；Metal <https://developer.apple.com/metal/>；MLX 文档 <https://ml-explore.github.io/mlx/build/html/>。
- 手机/平板必须记录：设备型号、SoC、OS 版本、内存/可用内存、屏幕/充电状态、是否插电、后台负载、温度传感器来源、测试次数与限流情况。**不要把电池温度说成芯片温度。**

## 5. 我们希望拿到的贡献（按难度）
1. **只需一份可复现链接**：你在自己的 GitHub 仓库发布 Release，写清硬件/版本/命令/原始日志，然后把链接加到 [INDEX.md](INDEX.md)。
2. **最小 demo**：选一个公开模型，在 NVIDIA/AMD/Intel/摩尔线程/昇腾/海光/寒武纪/沐曦/MediaTek/Apple 任一平台跑通并附结果。
3. **对比报告**：同一模型、同一输入、同一输出质量检查下，对比两个或多个后端（如 CUDA vs ROCm、CPU vs NPU、FP16 vs INT8）。
4. **无需提供账号**：不要上传许可证密钥、云账号、远程桌面权限或设备序列号；只要你的日志和可复现命令。

## 6. 如何不误导读者
- 每条结果都注明是“厂商宣称 / 社区报告 / 我们实测 / 未验证”。
- 区分峰值性能与持续性能；记录模型精度、量化方式和失败案例。
- 不把一个模型/一个投影层的微基准外推为整机或所有模型的性能。
- 没有硬件的平台就明确写“未测试/欢迎认领”，不写“支持”。

## 7. 更新记录
- 2027-01-01：初版；范围涵盖 PC GPU（NVIDIA/AMD/Intel/摩尔线程）、国产信创（昇腾/海光/寒武纪/沐曦等）、MediaTek、Apple。
- 2027-01-01 更新：新增 NPU 与边缘加速器选项（Qualcomm Hexagon、MediaTek APU、Kirin HiAI、Apple Neural Engine、Intel NPU、AMD Ryzen AI、Samsung Exynos、Google Tensor、Rockchip、Horizon BPU、Hailo、Jetson DLA、Coral Edge TPU、Arm Ethos-U、MCU/MPU NPU），以及 Apple Metal GPU 计算路线（Metal/MPS/MLX）。这些都是生态候选/待贡献，未在本项目实测。
- 本文件的资料来自公开官方文档或公开技术报告；版本与兼容性以各厂商最新文档为准。