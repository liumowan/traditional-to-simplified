#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量将 Markdown 文件从繁体中文转换为简体中文
保持文件格式和布局不变
同时转换文件名和目录名
使用多种转换方法确保准确性
"""

import os
import sys
from pathlib import Path

# 手动映射表：处理一些特殊或生僻的繁体字
MANUAL_MAP = {
    '募': '慕',  # 募强 -> 慕强
    '慈': '雌',  # 慈性 -> 雌性
    '藉': '戒',  # 藉烟 -> 戒烟
    '隱': '隐',  # 隐匙 -> 隐匙
    '允': '孕',  # 受允 -> 受孕
    '異': '异',  # 异见 -> 异见
    '幾': '几',  # 几本 -> 几本
    '換': '换',  # 换形 -> 换形
    '尖': '奸',  # 强尖 -> 强奸
    '鬥': '斗',  # 斗的 -> 斗的
    '話': '话',  # 慈话 -> 雌话
    '籌': '筹',  # 有筹必报
    '報': '报',  # 有筹必报
    '廉': '镰',  # 廉昌 -> 镰昌
    '昌': '仓',  # 镰昌 -> 镰仓
    '窮': '穷',  # 去穷化
    '喚': '唤',  # 慈唤 -> 雌唤
    '負': '负',  # 负极
    '極': '极',  # 负极
    '無': '无',  # 性无能
    '逢': '废',  # 逢逼 -> 废逼
    '學': '学',  # 学员
    '員': '员',  # 学员
    '與': '与',  # 与女生
    '關': '关',  # 关系
    '係': '系',  # 关系
    '體': '体',  # 肢体
    '際': '际',  # 实际
    '實': '实',  # 实际
    '優': '优',  # 优惠
    '課': '课',  # 课程
}

# 尝试使用多个转换库，按优先级顺序
converter = None
converter_name = None

# 优先使用 opencc，它更准确
try:
    import opencc
    converter = opencc.OpenCC('t2s')  # 繁体转简体
    converter_name = 'opencc'
    print("使用 opencc 库进行转换")
except ImportError:
    try:
        # 如果 opencc 不可用，尝试安装
        print("正在安装 opencc-python-reimplemented 库...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "opencc-python-reimplemented", "-q"])
        import opencc
        converter = opencc.OpenCC('t2s')
        converter_name = 'opencc'
        print("使用 opencc 库进行转换")
    except:
        # 如果 opencc 安装失败，使用 zhconv 作为备选
        try:
            import zhconv
            converter = lambda text: zhconv.convert(text, 'zh-cn')
            converter_name = 'zhconv'
            print("使用 zhconv 库进行转换")
        except ImportError:
            print("正在安装 zhconv 库...")
            import subprocess
            subprocess.check_call([sys.executable, "-m", "pip", "install", "zhconv", "-q"])
            import zhconv
            converter = lambda text: zhconv.convert(text, 'zh-cn')
            converter_name = 'zhconv'
            print("使用 zhconv 库进行转换")


def apply_manual_map(text):
    """应用手动映射表"""
    for traditional, simplified in MANUAL_MAP.items():
        text = text.replace(traditional, simplified)
    return text


def convert_text(text):
    """转换文本从繁体到简体，使用多种方法"""
    if converter:
        # 先使用转换库
        result = converter(text)
        # 再应用手动映射表
        result = apply_manual_map(result)
        return result
    # 如果没有转换库，只使用手动映射
    return apply_manual_map(text)


def convert_file(file_path):
    """转换单个文件从繁体到简体"""
    try:
        # 读取文件内容，使用 UTF-8 编码
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 转换为简体中文
        simplified_content = convert_text(content)
        
        # 如果内容有变化，才写入文件
        if content != simplified_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(simplified_content)
            return True
        return False
    except Exception as e:
        print(f"转换文件 {file_path} 时出错: {e}")
        return False


def convert_filename(file_path):
    """转换文件名从繁体到简体"""
    try:
        parent = file_path.parent
        old_name = file_path.name
        
        # 转换文件名
        new_name = convert_text(old_name)
        
        # 如果文件名有变化，重命名文件
        if old_name != new_name:
            new_path = parent / new_name
            # 如果新文件名已存在，添加后缀
            counter = 1
            while new_path.exists() and new_path != file_path:
                name_part, ext_part = os.path.splitext(new_name)
                new_name = f"{name_part}_{counter}{ext_part}"
                new_path = parent / new_name
                counter += 1
            
            if new_path != file_path:
                file_path.rename(new_path)
                return new_path
        return file_path
    except Exception as e:
        print(f"重命名文件 {file_path} 时出错: {e}")
        return file_path


def convert_directory_name(dir_path):
    """转换目录名从繁体到简体"""
    try:
        parent = dir_path.parent
        old_name = dir_path.name
        
        # 转换目录名
        new_name = convert_text(old_name)
        
        # 如果目录名有变化，重命名目录
        if old_name != new_name:
            new_path = parent / new_name
            # 如果新目录名已存在，添加后缀
            counter = 1
            while new_path.exists() and new_path != dir_path:
                new_name_with_counter = f"{new_name}_{counter}"
                new_path = parent / new_name_with_counter
                counter += 1
            
            if new_path != dir_path:
                dir_path.rename(new_path)
                return new_path
        return dir_path
    except Exception as e:
        print(f"重命名目录 {dir_path} 时出错: {e}")
        return dir_path


def main():
    """主函数：遍历所有 md 文件并转换"""
    # 获取当前目录
    current_dir = Path('.')
    
    # 首先转换所有目录名（从深层到浅层）
    print("正在转换目录名...")
    all_dirs = sorted([d for d in current_dir.rglob('*') if d.is_dir()], 
                      key=lambda x: len(str(x)), reverse=True)
    
    dir_renamed = {}
    for dir_path in all_dirs:
        new_dir_path = convert_directory_name(dir_path)
        if new_dir_path != dir_path:
            dir_renamed[str(dir_path)] = new_dir_path
    
    # 查找所有 .md 文件
    md_files = list(current_dir.rglob('*.md'))
    
    if not md_files:
        print("未找到任何 .md 文件")
        return
    
    print(f"找到 {len(md_files)} 个 Markdown 文件")
    print("开始转换文件内容和文件名...")
    
    converted_count = 0
    renamed_count = 0
    skipped_count = 0
    
    for i, md_file in enumerate(md_files, 1):
        # 显示进度
        if i % 100 == 0 or i == len(md_files):
            print(f"进度: {i}/{len(md_files)}")
        
        # 转换文件内容
        content_changed = convert_file(md_file)
        
        # 转换文件名
        new_file_path = convert_filename(md_file)
        name_changed = new_file_path != md_file
        
        if content_changed or name_changed:
            if content_changed:
                converted_count += 1
            if name_changed:
                renamed_count += 1
        else:
            skipped_count += 1
    
    print(f"\n转换完成！")
    print(f"已转换内容: {converted_count} 个文件")
    print(f"已重命名: {renamed_count} 个文件")
    print(f"跳过（无需转换）: {skipped_count} 个文件")
    print(f"已转换目录: {len(dir_renamed)} 个")


if __name__ == '__main__':
    main()

