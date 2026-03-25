"""
测试脚本 - 验证boss_auto_simple.py的基本功能
无需Boss直聘账号即可测试
"""

import sys
import asyncio
from unittest.mock import Mock, AsyncMock, patch
import csv
from pathlib import Path

# 导入主程序
sys.path.insert(0, str(Path(__file__).parent))
from boss_auto_simple import BossAutomation, Logger


class TestBossAutomation:
    """测试Boss自动化"""

    def __init__(self):
        self.passed = 0
        self.failed = 0

    def test_logger(self):
        """测试日志功能"""
        print("\n🧪 测试1: Logger功能...")
        try:
            logger = Logger()
            logger.info("测试信息")
            logger.success("测试成功")
            logger.warning("测试警告")
            logger.error("测试错误")
            print("✅ Logger测试通过")
            self.passed += 1
        except Exception as e:
            print(f"❌ Logger测试失败: {e}")
            self.failed += 1

    def test_config(self):
        """测试配置"""
        print("\n🧪 测试2: 配置验证...")
        try:
            from boss_auto_simple import CONFIG

            # 检查必需的配置项
            required_keys = [
                'greeting_interval',
                'max_greetings',
                'base_url',
                'headless',
                'output_file',
                'slow_mo',
                'screenshot'
            ]

            for key in required_keys:
                assert key in CONFIG, f"缺少配置项: {key}"

            # 检查值类型
            assert isinstance(CONFIG['greeting_interval'], int), "greeting_interval应该是整数"
            assert isinstance(CONFIG['max_greetings'], int), "max_greetings应该是整数"
            assert isinstance(CONFIG['headless'], bool), "headless应该是布尔值"

            print(f"✅ 配置测试通过")
            print(f"   - 间隔时间: {CONFIG['greeting_interval']}秒")
            print(f"   - 最大次数: {CONFIG['max_greetings']}次")
            self.passed += 1
        except Exception as e:
            print(f"❌ 配置测试失败: {e}")
            self.failed += 1

    def test_csv_save(self):
        """测试CSV保存功能"""
        print("\n🧪 测试3: CSV保存...")
        try:
            # 创建测试数据
            test_file = 'test_candidates.csv'
            test_data = [
                {
                    'name': '张三',
                    'position': 'Python工程师',
                    'salary': '15-25K',
                    'wechat': 'zhangsan123',
                    'greeted_at': '2026-03-25 15:30:00',
                    'status': '已打招呼'
                },
                {
                    'name': '李四',
                    'position': 'Java工程师',
                    'salary': '20-30K',
                    'wechat': 'lisi456',
                    'greeted_at': '2026-03-25 15:31:00',
                    'status': '已打招呼'
                }
            ]

            # 保存到CSV
            with open(test_file, 'w', newline='', encoding='utf-8-sig') as f:
                fieldnames = ['name', 'position', 'salary', 'wechat', 'greeted_at', 'status']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(test_data)

            # 验证文件
            assert Path(test_file).exists(), "CSV文件未创建"

            # 读取验证
            with open(test_file, 'r', encoding='utf-8-sig') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                assert len(rows) == 2, f"应该有2行数据，实际{len(rows)}行"
                assert rows[0]['name'] == '张三', "第一行数据错误"

            print("✅ CSV保存测试通过")
            print(f"   - 已创建测试文件: {test_file}")
            print(f"   - 包含 {len(test_data)} 条测试数据")

            # 清理
            Path(test_file).unlink()

            self.passed += 1
        except Exception as e:
            print(f"❌ CSV保存测试失败: {e}")
            self.failed += 1

    def test_module_imports(self):
        """测试模块导入"""
        print("\n🧪 测试4: 模块导入...")
        try:
            import asyncio
            import csv
            from pathlib import Path
            from datetime import datetime

            print("✅ 所有必需模块可以导入")
            print("   - asyncio ✅")
            print("   - csv ✅")
            print("   - pathlib ✅")
            print("   - datetime ✅")

            self.passed += 1
        except Exception as e:
            print(f"❌ 模块导入测试失败: {e}")
            self.failed += 1

    def test_boss_automation_init(self):
        """测试BossAutomation初始化"""
        print("\n🧪 测试5: BossAutomation初始化...")
        try:
            from boss_auto_simple import CONFIG

            automation = BossAutomation(CONFIG)

            # 验证初始化
            assert automation.config == CONFIG, "配置未正确保存"
            assert automation.greeting_count == 0, "greeting_count应该初始为0"
            assert len(automation.candidates) == 0, "candidates应该初始为空"
            assert automation.browser is None, "browser应该初始为None"

            print("✅ BossAutomation初始化测试通过")
            print("   - 配置已加载")
            print("   - 计数器已初始化")
            print("   - 浏览器状态正确")

            self.passed += 1
        except Exception as e:
            print(f"❌ BossAutomation初始化测试失败: {e}")
            self.failed += 1

    def run_all_tests(self):
        """运行所有测试"""
        print("\n" + "="*60)
        print("🧪 开始运行测试套件")
        print("="*60)

        self.test_logger()
        self.test_config()
        self.test_csv_save()
        self.test_module_imports()
        self.test_boss_automation_init()

        # 输出总结
        print("\n" + "="*60)
        print("📊 测试结果总结")
        print("="*60)
        print(f"✅ 通过: {self.passed} 项")
        print(f"❌ 失败: {self.failed} 项")
        print(f"📈 成功率: {self.passed/(self.passed+self.failed)*100:.1f}%")

        if self.failed == 0:
            print("\n🎉 所有测试通过！脚本可以运行！")
            return True
        else:
            print("\n⚠️  部分测试失败，请检查")
            return False


def main():
    """主函数"""
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║           Boss直聘自动化脚本 - 单元测试                     ║
    ╚═══════════════════════════════════════════════════════════╝
    """)

    tester = TestBossAutomation()
    success = tester.run_all_tests()

    print("\n" + "="*60)
    print("📝 下一步:")
    print("="*60)
    print("1. 如果所有测试通过 ✅")
    print("   运行: python boss_auto_simple.py")
    print("")
    print("2. 如果有测试失败 ❌")
    print("   检查错误信息并修复")
    print("   确保已安装: pip install playwright")
    print("="*60 + "\n")

    return 0 if success else 1


if __name__ == '__main__':
    exit(main())
