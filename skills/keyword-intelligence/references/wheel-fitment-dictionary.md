# 轮毂行业参数词典

## 产品与结构
- forged wheels：锻造轮毂
- cast wheels：铸造轮毂
- monoblock：单片式
- two-piece / 2 piece：两片式
- three-piece / 3 piece：三片式
- flow formed：旋压/流压成型（按产品实际工艺核验）
- concave：凹面造型
- deep dish：深唇造型

## 尺寸与安装参数
- diameter：轮毂直径，通常以 inch 表示
- width：轮毂宽度，通常以 inch 表示
- j_value：轮辋宽度标识中的 J
- offset_et：偏距，单位 mm；保留 ET 前缀与数值
- pcd：螺栓孔分布圆/孔距，标准化示例 5x112
- center_bore_cb：中心孔直径，单位 mm
- bolt_pattern：与 PCD 对应的螺栓孔型表达，避免重复计数
- load_rating：承载能力，保留单位与测试依据
- brake_clearance：制动系统间隙/卡钳适配，需具体轮型和测试依据
- backspacing：后距；不能仅凭 ET 推断，需结合宽度及测量定义

## 车型适配维度
make、model、trim、chassis_code、model_year_start、model_year_end、market、drivetrain、brake_package、OEM/aftermarket。

## 数据约束
- 单位必须显式保存。
- ET、CB、PCD、尺寸必须保留原始值。
- 不同市场、年款、配置、制动套件的 fitment 不得无条件合并。
- OEM 参数与 aftermarket 推荐参数分开保存。
- 任何缺失或未验证的工程参数使用 null 和状态字段，不得推测填充。
