# JSON Diff CLI

[English](README.md) · [MIT 许可证](LICENSE) · [版本记录](CHANGELOG.md)

递归比较 JSON 文件，忽略对象键顺序，使用 JSON Pointer 显示新增、删除和替换的值。

![终端输出示意图](docs/demo.svg)

## 安装

需要 Python 3.9 或更高版本，无第三方运行时依赖。

```sh
git clone https://github.com/lihefanqh-collab/json-diff-cli.git
cd json-diff-cli
python -m pip install .
```

也可在虚拟环境中使用：

```sh
python -m pip install "git+https://github.com/lihefanqh-collab/json-diff-cli.git"
```

目前尚未发布至 PyPI。

## 使用

```sh
json-diff-cli old.json new.json
json-diff-cli old.json new.json --json
```

无需安装也可运行 `python json_diff.py --help`。

## 测试

```sh
python -m unittest discover -v
```

数组按位置比较，整数与浮点数区分；输出不是可执行 JSON Patch。退出码：0 相同、1 不同、2 输入无效。

## 贡献

欢迎提交问题和改进建议。如能节省你的时间，欢迎 Star。

## 许可证

[MIT](LICENSE)。

## 0.2.0 新功能

`--ignore-path /meta/timestamp` 忽略指定 JSON Pointer 及其后代差异（祖先节点本身变化仍会显示）；可重复指定。重复 JSON 键会报错，避免静默丢失数据。`--version` 显示版本号。
