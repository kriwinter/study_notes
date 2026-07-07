## python基础

### python变量

#### 变量引用模型

```mermaid
graph TB
    subgraph 变量名空间 ["变量名空间（Namespace）"]
        a["a"]
        b["b"]
        lst["lst"]
        lst2["lst2"]
    end

    subgraph 内存堆 ["内存堆（Heap）— 对象真正所在"]
        obj100["int 对象<br/>值: 100<br/>id: 0x01"]
        obj200["int 对象<br/>值: 200<br/>id: 0x02"]
        objList["list 对象<br/>值: [1, 2, 3]<br/>id: 0x03"]
    end

    a   -- "a = 100" --> obj100
    b   -- "b = 100<br/>同一对象！" --> obj100
    lst -- "lst = [1,2,3]" --> objList
    lst2 -- "lst2 = lst<br/>同一对象！" --> objList
    a   -. "a = 200 后<br/>箭头重新指向" .-> obj200

    style obj100 fill:#0F6E56,stroke:#0F6E56,color:#fff
    style obj200 fill:#185FA5,stroke:#185FA5,color:#fff
    style objList fill:#534AB7,stroke:#534AB7,color:#fff
    style a fill:#E1F5EE,stroke:#5DCAA5
    style b fill:#E1F5EE,stroke:#5DCAA5
    style lst fill:#E1F5EE,stroke:#5DCAA5
    style lst2 fill:#E1F5EE,stroke:#5DCAA5
```

#### 赋值与重新赋值过程

```mermaid
sequenceDiagram
    participant NS as 变量名空间
    participant H as 内存堆

    Note over H: 小整数缓存：-5 ~ 256 已预先存在

    NS->>H: a = 100
    H-->>NS: a 指向 int(100) 对象

    NS->>H: b = 100
    H-->>NS: b 指向同一个 int(100) 对象

    NS->>H: a = 200
    H-->>NS: a 的引用改为指向 int(200)
    Note over NS: b 仍然指向 int(100)，不受影响

    NS->>H: lst = [1, 2, 3]
    H-->>NS: lst 指向 list 对象

    NS->>H: lst2 = lst
    H-->>NS: lst2 指向同一个 list 对象
    Note over NS: lst.append(4) 会影响 lst2！

```

#### 可变 vs 不可变对象对比

```mermaid
graph LR
    subgraph 不可变对象
        direction TB
        i1["a = 100"]
        i2["a = 200"]
        i3["重新赋值 = 创建新对象<br/>旧对象若无引用则被 GC 回收"]
        i1 --> i2 --> i3
    end

    subgraph 可变对象
        direction TB
        m1["lst = [1, 2, 3]"]
        m2["lst.append(4)"]
        m3["原地修改对象<br/>所有引用该对象的变量都受影响"]
        m1 --> m2 --> m3
    end

    style i3 fill:#FCEBEB,stroke:#E24B4A
    style m3 fill:#FCEBEB,stroke:#E24B4A

```

#### 函数参数传递

```mermaid
graph TB
    subgraph 调用方
        ca["a = 10"]
        cl["lst = [1, 2, 3]"]
    end

    subgraph 函数内部
        fa["形参 x = a<br/>x 和 a 指向同一对象"]
        fl["形参 y = lst<br/>y 和 lst 指向同一对象"]
        fx["x = 20<br/>不可变：创建新对象，不影响 a"]
        fy["y.append(4)<br/>可变：原地修改，a 也受影响！"]
    end

    ca --> fa
    cl --> fl
    fa --> fx
    fl --> fy

    style fx fill:#E1F5EE,stroke:#5DCAA5
    style fy fill:#FCEBEB,stroke:#E24B4A

```



### 字符编码

```mermaid
flowchart TB
    subgraph 字符编码
        A1[ASCII编码] --> A2[每个字符8位<br>范围：0-127]
        B1[Unicode编码] --> B2[每个字符32位<br>范围：0-65535]
        C1[UTF-8编码] --> C2[可变长度编码<br>1-4字节]
        D1[GBK编码] --> D2[中文双字节编码]
    end
    
    subgraph Python字符编码操作
        E1[ord'字符'] --> E2[返回Unicode编码]
        F1[chr'数字'] --> F2[返回对应字符]
        G1['\uXXXX'] --> G2[Unicode转义]
        H1[str.encode] --> H2[字符串→字节串]
        I1[bytes.decode] --> I2[字节串→字符串]
        J1[len'字符串'] --> J2[返回字符数量]
    end
    
    subgraph 字符串格式化
        K1[%占位符] --> K2[%d整数 %f浮点 %s字符串]
        L1[format方法] --> L2[str.format'参数']
        M1[f字符串] --> M2[f'变量:格式']
    end
    
    subgraph 格式说明符
        N1[宽度.精度] --> N2[%3.1f表示<br>总宽3，小数1位]
        O1[%%] --> O2[输出字面量%]
    end
    
    字符编码 --> Python字符编码操作
    Python字符编码操作 --> 字符串格式化
    字符串格式化 --> 格式说明符

```

### 其他数据类型

```mermaid
flowchart TB
    subgraph 列表list["<b>列表 list</b> 可变 · 有序"]
        direction TB
        L1["<b>创建</b><br/>空:  或 list<br/>多元素: a,b,c<br/>单元素: 1"]
        L2["<b>访问</b><br/>正索引: 0<br/>负索引: -1<br/>切片: start:end:step"]
        L3["<b>增</b><br/>append 末尾<br/>insert 位置插入<br/>extend 合并"]
        L4["<b>删</b><br/>pop 末尾弹出<br/>remove 按值删<br/>del 按索引删<br/>clear 清空"]
        L5["<b>查</b><br/>in 判断存在<br/>index 找索引<br/>count 计数"]
        L6["<b>改</b><br/>直接赋值: 0=x<br/>切片赋值"]
        L7["<b>排序</b><br/>sort 原地排序<br/>sorted 返回新列表<br/>reverse 反转"]
    end
    
    subgraph 元组tuple["<b>元组 tuple</b> 不可变 · 有序"]
        direction TB
        T1["<b>创建</b><br/>空:  或 tuple<br/>多元素: a,b,c<br/>单元素: 1, 必须加逗号"]
        T2["<b>访问</b><br/>正索引: 0<br/>负索引: -1<br/>切片: start:end:step"]
        T3["<b>查</b><br/>in 判断存在<br/>index 找索引<br/>count 计数"]
        T4["<b>特性</b><br/>不可修改<br/>内存小 · 速度快<br/>可作字典键"]
    end
    
    subgraph 应用场景
        S1["动态数据集合 → 列表"]
        S2["固定配置数据 → 元组"]
        S3["函数返回多值 → 元组"]
        S4["字典的键 → 元组"]
    end
    
    列表list -- 对比 --> 元组tuple
    元组tuple -- 选择 --> 应用场景

```

### 条件判断

```mermaid
flowchart TD
    A["条件: if 条件1: ..."] -->|"True"| B["执行代码块1"]
    A -->|"False"| C{"elif 条件2"}
    C -->|"True"| D["执行代码块2"]
    C -->|"False"| E["else:<br/>兜底执行"]

```

### 模式匹配

```mermaid
flowchart LR
    subgraph 基本匹配
        M1["match value"] -->|"case 'x':"| N1["执行"]
        M1 -->|"case 'a' | 'b':"| N2["或模式"]
        M1 -->|"case _:"| N3["<br/>通配符兜底"]
    end
    
    subgraph 解构匹配
        D1["case x, y:"] --> D2["解构元组/列表"]
    end
    
    subgraph 守卫条件
        G1["case x if x>0:"] --> G2["满足守卫才执行"]
    end

```

### 循环

```mermaid
flowchart TB
    subgraph for循环
        F1["for i in range n"] --> F2{"遍历完成?"}
        F2 -->|"否"| F3["执行循环体"]
        F3 --> F2
        F2 -->|"是"| F4["退出"]
        F3 -->|"break"| F5["强制退出"]
        F3 -->|"continue"| F3
    end
    
    subgraph while循环
        W1["while 条件"] --> W2{"条件为真?"}
        W2 -->|"是"| W3["执行循环体"]
        W3 --> W2
        W2 -->|"否"| W4["退出"]
    end
    
    subgraph for-else
        E1["for ... else:<br/>循环正常结束执行<br/>有 break 则不执行"]
    end

```

### 字典

```mermaid
flowchart TB
    subgraph dict字典["<b>dict 字典</b><br/>键唯一 · 无序 · 哈希存储"]
        D1["创建: key:value"]
        D2["访问: d key"]
        D3["增改: d key = value"]
        D4["删除: d.pop key"]
        D5["判断: key in d"]
        D6["安全取值: d.get key, default"]
        D7["遍历: for k,v in d.items"]
    end

```

### 集合

```mermaid
flowchart TB
    subgraph set["<b>set 集合</b><br/>元素唯一 · 无序 · 哈希存储"]
        direction LR
        S1["<b>创建</b><br/>s=1,2,3<br/>空集: set"]
        S2["<b>增</b><br/>s.add x"]
        S3["<b>删</b><br/>s.remove x 不存在报错
s.discard x 不报错"]
        S4["<b>判断</b><br/>x in s"]
    end
    
    subgraph 运算["集合运算"]
        direction LR
        A["交集: s1 & s2"]
        B["并集: s1 | s2"]
        C["差集: s1 - s2"]
        D["对称差: s1 ^ s2"]
    end

```

### 函数

#### 函数定义

```mermaid
flowchart TB
    subgraph 函数定义
        A["<b>def 函数名 参数:</b><br/>    函数体<br/>    return 返回值"]
    end
    
    subgraph 返回值
        B["return 返回结果<br/>无 return → 返回 None"] --> C["多返回值<br/>实际返回 tuple"]
    end
    
    subgraph 空函数
        D["def nop():<br/>    pass 占位"]
    end
    
    subgraph 内置函数
        E["max min abs"] --> F["类型转换<br/>int float str"]
    end
    
    函数定义 --> 返回值
    函数定义 --> 空函数
    函数定义 --> 内置函数

```

#### 函数参数

```mermaid
flowchart LR
    subgraph 参数类型
        A["<b>位置参数</b><br/>def f a,b
按顺序传 必填"] --> B
        
        C["<b>默认参数</b><br/>def f a,n=2
可不传 有默认值"] --> B
        
        D["<b>可变参数</b><br/>def f *args
接收任意个 转 tuple"] --> B
        
        E["<b>关键字参数</b><br/>def f **kwargs
接收键值对 转 dict"] --> B
        
        F["<b>命名关键字</b><br/>def f ,*,c,d
*后必须用 key=value"] --> B
    end
    
    subgraph 调用结果
        B["函数调用<br/>f 1,2,n=3<br/>*args **kwargs"]
    end

```

#### 参数类型检查

```mermaid
flowchart TD
    A["isinstance x, int,float"] -->|"True"| B["类型正确 继续执行"]
    A -->|"False"| C["<b>raise TypeError</b><br/>抛出异常提示用户"]
    C --> D["程序中断<br/>显示错误信息"]

```

#### 递归函数

```mermaid
flowchart TD
    A["<b>递归三要素</b>"] --> B["1. 终止条件<br/>if n == 1: return"]
    A --> C["2. 函数核心逻辑<br/>本层要做的事"]
    A --> D["3. 自我调用<br/>参数要朝终止条件逼近"]
    
    subgraph 汉诺塔示例
        E["move n,A,B,C"] --> F{"n == 1?"}
        F -->|"是"| G["A --  C 直接移动"]
        F -->|"否"| H["1. move n-1,A,C,B<br/>把上面 n-1 移到 B"]
        H --> I["2. A --  C 移动最底层"]
        I --> J["3. move n-1,B,A,C<br/>把 n-1 从 B 移到 C"]
    end

```

