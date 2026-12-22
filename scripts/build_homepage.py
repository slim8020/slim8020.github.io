"""Build the single-page company site separately from the GitHub Pages blog."""

import shutil
import tempfile
from pathlib import Path

try:
    from .build import ROOT, BuildError, check_links, require
except ImportError:
    from build import ROOT, BuildError, check_links, require

PUBLIC_FILES = {'index.html', 'en/index.html', '404.html', 'styles.css', 'robots.txt', 'sitemap.xml', '_headers', '_routes.json'}
IDENTITY = '<meta name="generator" content="NOLEUNJA LAB homepage">'


def build_homepage(output, source=ROOT / 'homepage'):
    output, source = Path(output).absolute(), Path(source).absolute()
    require(not source.is_symlink() and source.is_dir(), '홈페이지 원본은 일반 디렉터리여야 합니다.')
    require(not output.is_symlink(), '출력 경로에 심볼릭 링크를 사용할 수 없습니다.')
    require(not source.resolve().is_relative_to(output.resolve()) and not output.resolve().is_relative_to(source.resolve()), '원본과 출력 경로를 분리하세요.')
    if output.exists():
        index = output / 'index.html'
        require(index.is_file() and IDENTITY in index.read_text(encoding='utf-8'), '홈페이지 산출물 외의 경로는 덮어쓰지 않습니다.')
        require(all(not p.is_symlink() and (p.is_dir() or p.relative_to(output).as_posix() in PUBLIC_FILES | {'favicon.svg'}) for p in output.rglob('*')), '출력 경로에 별도 파일이 있습니다.')
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix='.homepage-build-', dir=output.parent))
    backup = staging.with_name(staging.name + '-previous')
    try:
        for name in PUBLIC_FILES:
            entry = source / name
            require(entry.is_file() and not entry.is_symlink(), '필수 홈페이지 파일을 확인하세요: ' + name)
            (staging / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(entry, staging / name)
        icon = ROOT / 'assets/brand/favicon.svg'
        require(icon.is_file() and not icon.is_symlink(), '공통 favicon을 확인하세요.')
        shutil.copyfile(icon, staging / 'favicon.svg')
        require(all(IDENTITY in (staging / name).read_text(encoding='utf-8') for name in ('index.html', 'en/index.html')), '홈페이지 식별 정보가 없습니다.')
        check_links(staging)
        if output.exists():
            output.rename(backup)
        try:
            staging.rename(output)
        except OSError:
            if backup.exists():
                backup.rename(output)
            raise
        if backup.exists():
            shutil.rmtree(backup)
    finally:
        if staging.exists():
            shutil.rmtree(staging)


if __name__ == '__main__':
    try:
        build_homepage(ROOT / 'homepage-site')
    except (BuildError, OSError) as error:
        raise SystemExit('홈페이지 빌드 실패: %s' % error)
    print('공식 홈페이지: homepage-site/ (HTML 3개, 공개 파일 9개)')
