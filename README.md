

## 首先使用conda 安装环境

```
conda create -n ProtAgent python=3.10
```

```
conda activate ProtAgent
```



## 首先安装ag2以及配套openai

```
pip install 'ag2[openai]' -i https://pypi.tuna.tsinghua.edu.cn/simple/
```

## 安装依赖

```
pip install -r layer1.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/
```

由于前面包会有numpy版本冲突，同时ForceGPT要求transformers>=4.32

所以安装第二层依赖

```
pip install -r layer2.txt -i https://pypi.tuna.tsinghua.edu.cn/simple/
```



## 额外说明

> `analyse_protein_structure_from_pdb` 依赖 mkdssp工具需要安装
>
> `fold_protein` 依赖`omegafold` 工具需要额外安装
>
> 如果是windows系统 用来生成mock protein的`generate-chroma` 会出现找不到文件的错误，需要自行修改对应/tmp存储路径