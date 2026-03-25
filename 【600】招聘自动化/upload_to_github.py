"""
GitHub自动上传脚本
使用方式：python upload_to_github.py
"""

import subprocess
import sys

def run_command(cmd, description=""):
    """运行命令"""
    print(f"\n🔄 {description}")
    print(f"命令: {cmd}")
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} - 成功")
            if result.stdout:
                print(result.stdout)
            return True
        else:
            print(f"❌ {description} - 失败")
            if result.stderr:
                print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ 执行错误: {e}")
        return False

def main():
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║           GitHub自动上传工具                              ║
    ╚═══════════════════════════════════════════════════════════╝
    """)

    # 获取GitHub信息
    print("\n请输入你的GitHub信息：")
    username = input("GitHub用户名: ").strip()
    if not username:
        print("❌ 用户名不能为空")
        return 1

    print("\n仓库名称（直接回车使用默认名称）")
    repo_name = input("仓库名称 [boss-recruitment-automation]: ").strip()
    if not repo_name:
        repo_name = "boss-recruitment-automation"

    print("\n仓库描述（直接回车使用默认描述）")
    description = input("描述 [Boss直聘自动化脚本]: ").strip()
    if not description:
        description = "Boss直聘自动化脚本 - 轻量级招聘工具"

    print(f"\n仓库信息确认：")
    print(f"  用户名: {username}")
    print(f"  仓库名: {repo_name}")
    print(f"  描述: {description}")

    confirm = input("\n确认继续？(y/n): ").strip().lower()
    if confirm != 'y':
        print("已取消")
        return 0

    # 构建仓库URL
    repo_url = f"https://github.com/{username}/{repo_name}.git"

    print(f"\n仓库地址: {repo_url}")

    # 检查git状态
    print("\n📋 检查Git状态...")
    result = run_command("git status", "检查Git仓库")
    if not result:
        print("❌ 当前目录不是Git仓库或Git未安装")
        return 1

    # 检查是否已有remote
    print("\n🔍 检查远程仓库...")
    result = subprocess.run("git remote", shell=True, capture_output=True, text=True)
    if result.stdout.strip():
        print(f"已存在remote: {result.stdout.strip()}")
        remove = input("是否删除已有的remote？(y/n): ").strip().lower()
        if remove == 'y':
            run_command("git remote remove origin", "删除已有的remote")

    # 添加remote
    if not run_command(f"git remote add origin {repo_url}", "添加远程仓库"):
        return 1

    # 重命名分支为main
    if not run_command("git branch -M main", "重命名分支为main"):
        return 1

    # 推送代码
    print("\n" + "="*60)
    print("🚀 准备推送代码到GitHub")
    print("="*60)
    print("\n⚠️  如果提示需要认证：")
    print("   1. 访问: https://github.com/settings/tokens")
    print("   2. 生成新的Personal Access Token")
    print("   3. 勾选 'repo' 权限")
    print("   4. 使用Token作为密码（不是GitHub密码）")
    print("\n按回车继续...")
    input()

    if not run_command("git push -u origin main", "推送代码到GitHub"):
        print("\n❌ 推送失败！")
        print("\n可能的原因：")
        print("1. 仓库尚未在GitHub创建")
        print("2. 用户名或仓库名错误")
        print("3. 认证失败（需要使用Personal Access Token）")
        print("\n请按以下步骤操作：")
        print(f"1. 访问 https://github.com/new")
        print(f"2. 创建仓库: {repo_name}")
        print(f"3. 描述: {description}")
        print("4. 不要勾选 'Add a README file'")
        print("5. 创建后重新运行此脚本")
        return 1

    print("\n" + "="*60)
    print("✅ 上传成功！")
    print("="*60)
    print(f"\n🎉 仓库地址: {repo_url}")
    print(f"\n📖 查看你的代码: {repo_url}")
    print("\n下一步：")
    print("1. 访问仓库地址，查看代码")
    print("2. 在README中添加项目徽章")
    print("3. 设置仓库描述和标签")
    print("4. 分享给其他人！")
    print("="*60 + "\n")

    return 0

if __name__ == '__main__':
    try:
        exit_code = main()
        input("\n按回车键退出...")
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n\n⚠️  用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
        input("\n按回车键退出...")
        sys.exit(1)
