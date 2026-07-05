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

