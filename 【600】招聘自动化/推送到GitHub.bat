@echo off
chcp 65001 >nul
echo ========================================
echo GitHub 自动上传脚本
echo ========================================
echo.

cd /d "C:\Users\86188\Desktop\obsidian知识库\【600】招聘自动化"

echo 当前目录:
cd
echo.

echo 检查Git状态...
git status
echo.

echo Git远程仓库:
git remote -v
echo.

echo ========================================
echo 准备推送到GitHub...
echo 仓库: https://github.com/townbsnmans0193984845-max/boss-recruitment-automation
echo ========================================
echo.

echo 如果提示认证:
echo - Username: townbsnmans0193984845-max
echo - Password: 粘贴你的Personal Access Token (不是GitHub密码!)
echo.
echo 按任意键开始推送...
pause >nul

echo.
echo 正在推送...
git push -u origin main

echo.
echo ========================================
if %errorlevel% equ 0 (
    echo ✅ 推送成功！
    echo.
    echo 访问你的仓库:
    echo https://github.com/townbsnmans0193984845-max/boss-recruitment-automation
) else (
    echo ❌ 推送失败
    echo.
    echo 可能的原因:
    echo 1. 网络连接问题
    echo 2. 仓库尚未在GitHub创建
    echo 3. 认证失败
    echo.
    echo 解决方案:
    echo 1. 访问 https://github.com/new 创建仓库
    echo 2. 获取Token: https://github.com/settings/tokens
    echo 3. 使用Token而不是密码
    echo 4. 或使用网页上传方式
)
echo ========================================
echo.

pause
