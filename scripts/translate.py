"""已停用：不再使用任何第三方翻译接口。

本项目此前的中文译文由 Google / 搜狗 / 阿里 / 彩云多引擎机翻生成，
质量很差。现已改为由人工（LLM 自身）逐段翻译并校对，禁止调用任何
第三方翻译 API。

新的翻译工作流见 scripts/zh_workflow.py：
  python scripts/zh_workflow.py export <批次名> <slug ...>   # 导出英文段落
  # 人工逐段翻译，写入 _work/<批次名>_zh.json
  python scripts/zh_workflow.py merge <批次名>                # 合并译文缓存
  python scripts/zh_workflow.py status                        # 查看进度

重建文档与站点：
  python scripts/build_docs.py && python scripts/build_site.py

运行本脚本会直接报错退出，以防止误用旧的机翻流程。
"""
import sys


def main():
    sys.stderr.write(
        "ERROR: scripts/translate.py 已停用——本项目禁止使用第三方翻译接口。\n"
        "中文译文改为人工逐段翻译校对，请使用 scripts/zh_workflow.py。\n"
    )
    return 1


if __name__ == "__main__":
    sys.exit(main())
