import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path


def replace(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        pending = Path(handle.name)
        try:
            handle.write(data)
            handle.close()
            os.replace(pending, path)
        finally:
            pending.unlink(missing_ok=True)


def apply_patch(original, patch):
    if hashlib.sha256(original).hexdigest() != patch['sha256']:
        raise ValueError('原始缓存校验失败，未修改文件。')
    messages = json.loads(original)
    if len(messages) != patch['count']:
        raise ValueError('语言资源条数不符。')
    for index, text in patch['changes'].items():
        messages[int(index)] = text
    return json.dumps(messages, ensure_ascii=False, separators=(',', ':')).encode('utf-8')


def main():
    parser = argparse.ArgumentParser(description='应用或还原 VS Code 简体中文差量补丁')
    parser.add_argument('action', choices=['apply', 'restore'])
    parser.add_argument('--cache', type=Path, required=True, help='nls.messages.json 的路径')
    parser.add_argument('--product', type=Path, required=True, help='安装目录下 resources/app/product.json 的路径')
    args = parser.parse_args()
    patch = json.loads(Path(__file__).with_name('patch.zh-cn.json').read_bytes())
    if json.loads(args.product.read_bytes()).get('commit') != patch['commit']:
        parser.exit(1, 'VS Code 构建不匹配，未修改文件。\n')
    cache = args.cache.resolve(strict=True)
    backup = cache.with_name(cache.name + '.zh-localization-backup')
    current = cache.read_bytes()
    if args.action == 'apply':
        updated = apply_patch(current, patch)
        with backup.open('xb') as handle:
            handle.write(current)
        replace(cache, updated)
        print('已应用；原始缓存已备份。')
    else:
        original = backup.read_bytes()
        if current != original and current != apply_patch(original, patch):
            parser.exit(1, '当前缓存不是此补丁生成的版本，未覆盖。\n')
        if hashlib.sha256(original).hexdigest() != patch['sha256']:
            parser.exit(1, '备份校验失败，未覆盖。\n')
        replace(cache, original)
        backup.unlink()
        print('已还原原始缓存。')


if __name__ == '__main__':
    main()
