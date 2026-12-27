# jpm

> **보관된 저장소입니다.** [Jihoop의 main 브랜치](https://github.com/jihoop-lang/jihoop)를
> 빌드한 뒤 `jihoop tool search --ko`로 검색하고 `jihoop install jsh`로 설치하세요.
> Jihoop은 소스에서 빌드하고 설치 내역을 따로 관리합니다.
> [이전 안내](https://github.com/jihoop-lang/jihoop/blob/main/docs/ko/tools.md)를 참고하세요.
> 아래 내용은 마지막 독립 버전을 설명합니다.

[Jihoop 프로젝트](https://jihoop-lang.github.io/ko/) · [기여 안내](https://github.com/jihoop-lang/.github/blob/main/CONTRIBUTING.ko.md)

[English](README.md) · [jihoop](https://github.com/jihoop-lang/jihoop) · [Jihoop Script](https://github.com/jihoop-lang/jihoop-script)

Linux x86-64와 ARM64, macOS ARM64, Windows x64에서
[jihoop-lang](https://github.com/jihoop-lang)의 프로그램을 명령으로 설치합니다.
`jpm`을 실행하면 [tui](https://github.com/jihoop-lang/tui)로 만든
프로그램 목록이 열립니다. 목록은 오프라인에서도 볼 수 있습니다.
목록에 없는 프로젝트도 저장소 이름으로 설치할 수 있습니다. jpm은 GitHub
릴리스 패키지를 받거나 [jbuild](https://github.com/jihoop-lang/jbuild)에
소스 빌드를 요청합니다. 다운로드, 설치 기록과 명령은 jpm이 관리합니다.

Jihoop이 처음이라면 아래 안내로 jpm을 설치하고 [첫 연습과 프로젝트](#jihoop-시작하기)를 실행해 보세요.

## Linux에 설치하기

[Linux 설치 안내](https://jihoop-lang.github.io/jpm/?lang=ko#linux)와 [설치 스크립트](https://jihoop-lang.github.io/jpm/install.sh)를 확인하세요.
스크립트에는 curl, GNU tar, gzip, coreutils가 필요합니다. 검증에는 GNU coreutils와 Ubuntu 26.04의 uutils가 제공하는 `sha256sum`을 모두 사용할 수 있습니다.
jsh 같은 프로그램을 내려받으려면 Git을 설치하세요.

```sh
curl -fsSL https://jihoop-lang.github.io/jpm/install.sh | sh &&
export PATH="$HOME/.local/bin:$PATH" &&
jpm doctor
```

스크립트가 SHA-256을 확인한 뒤 `~/.local/bin/jpm`을 연결합니다. 레지스트리와
jpm 전용 jbuild, Jihoop 컴파일러가 포함됩니다. 같은 스크립트를 다시 실행해
업데이트하세요. 기존 jpm 관리 설치는 `jpm update jpm`을 사용합니다.

[jsh 셸](https://jihoop-lang.github.io/jsh/?lang=ko)을 사용하려면 다음 명령을 실행하세요.

```sh
jpm install jsh
jsh
```

[jterm](https://github.com/jihoop-lang/jterm)을 설치하면 별도 창에서 jsh를
실행할 수 있습니다. Wayland 데스크톱, Vulkan 1.1과 libxkbcommon이
필요합니다. 패키지에는 빌드에 쓴 gui 커밋의 글꼴이 포함됩니다.
jway는 화면 테스트에서만 사용합니다.

```sh
jpm install jterm
jterm -e jsh
```

## macOS와 Windows에 설치하기

[macOS ARM64](https://jihoop-lang.github.io/jpm/?lang=ko#macos) 또는
[Windows x64](https://jihoop-lang.github.io/jpm/?lang=ko#windows) 압축 파일과
[SHA256SUMS](https://jihoop-lang.github.io/jpm/downloads/SHA256SUMS)를 같은 폴더에 받으세요.
압축 파일에는 jpm, 레지스트리, jbuild, Jihoop 컴파일러와 라이브러리, 오프라인 설명서가
포함됩니다. 압축을 푼 뒤에는 폴더 구조를 그대로 유지하세요. 아래 명령은 파일을 내려받은
폴더에서 실행합니다.

macOS에서는 터미널을 사용하세요.

```sh
bundle=jpm-v0.3.0-aarch64-macos
awk -v name="$bundle.tar.gz" '$2 == name' SHA256SUMS |
  shasum -a 256 -c - &&
tar -xzf "$bundle.tar.gz" &&
export PATH="$HOME/.local/bin:$PWD/$bundle/bin:$PATH" &&
jpm doctor
```

Windows에서는 PowerShell을 사용하세요.

```powershell
& {
  $ErrorActionPreference = 'Stop'
  $bundle = 'jpm-v0.3.0-x86_64-windows'
  $file = "$bundle.tar.gz"
  $hash = (Get-FileHash $file -Algorithm SHA256).Hash
  if ("$hash  $file" -notin (Get-Content .\SHA256SUMS)) {
    throw 'Checksum mismatch'
  }
  tar.exe -xzf $file
  if ($LASTEXITCODE) { throw 'Extraction failed' }
  $bin = "$env:USERPROFILE\.local\bin"
  $env:Path = "$bin;$PWD\$bundle\bin;$env:Path"
  jpm.exe doctor
}
```

이 명령으로 바꾼 PATH는 현재 터미널에서만 적용됩니다. jpm으로 설치한 명령을 먼저
찾도록 사용자 패키지 경로를 앞에 두세요. 도구를 업데이트하려면 새 버전의 압축을
다른 폴더에 풀고 PATH를 바꾸세요. 사용자 패키지는 `JPM_PREFIX`에 그대로 남습니다.
온라인 설치에는 Git과 curl이 필요합니다. 레지스트리를 탐색하거나 로컬에서 네이티브
프로그램을 빌드할 때는 인터넷 연결이 필요 없습니다.

## Jihoop 시작하기

웹사이트의 jpm 0.3.0 설치 파일에는 Jihoop 0.19.0이 들어 있습니다.
설치한 터미널에서 첫 연습을 시작하세요. 입력을 기다리면 `6 * 7`을
입력해 등불의 개수를 구해 보세요. 힌트는 `:hint`, 종료는 `:quit`입니다.

```sh
jpm learn --ko
```

`jpm learn --list`로 연습 목록을 보고 `jpm learn --ko 6`으로 증명에 도전할 수
있습니다. 화면에 `jihoop learn`이 나오면 같은 인수를 `jpm learn` 뒤에 붙여도
됩니다. 영어로 연습하려면 `jpm learn --en`을 실행하세요.
이미 jpm으로 Jihoop을 설치했다면 그 컴파일러를 먼저 사용합니다.
컴파일러를 업데이트하거나 `JIHOOP`에 Jihoop 0.19.0 실행 파일 경로를 지정하세요.

새 프로젝트를 만들 때는 아직 없는 폴더 이름을 고르세요.
`jpm init`이 성공하면 나머지 명령을 실행하세요.

```sh
jpm init gardens
cd gardens
jpm run .
```

처음에는 `Hello, jihoop!`이 나옵니다. `src/main.jhp`의 한 줄을 아래 코드로
바꾸고 `jpm run .`을 다시 실행하면 1, 4, 9가 차례로 나옵니다.
범위의 끝을 4로 바꾸면 마지막 줄에 어떤 수가 나올지 맞혀 보세요.

```jihoop
fn square(n) = n * n
for n in 1..=3 { println(square(n)) }
```

점 하나는 현재 폴더의 `jihoop.jihoop`을 가리킵니다. 컴파일러가 로컬 의존성을
사용해 진입 파일을 실행하며 기존 설치는 그대로 유지됩니다. 캐시에 없는
의존성은 먼저 `jpm deps fetch`로 받으세요. 진입 파일이 `.jhps`라면 Jihoop
Script가 필요합니다. `jpm run . -- "두 단어"`는 인수 하나를 전달합니다.
`jpm run 이름`은 기존처럼 설치한 명령을 실행합니다. 프로그램과 연습 답안이
내 계정 권한으로 실행되므로 신뢰할 수 있는 코드만 실행하세요.

## macOS ARM64와 Windows x64에서 빌드하기

jpm 저장소를 내려받고 Git, 현재 운영체제용 [Jihoop 컴파일러](https://github.com/jihoop-lang/jihoop)와
[jbuild](https://github.com/jihoop-lang/jbuild)를 PATH에 추가하세요.
목록을 탐색하려면 UTF-8 터미널이 필요하고 GitHub에서 파일을 받을 때는 curl을 사용합니다.
설치할 프로그램도 현재 운영체제를 지원해야 합니다. 공식 jsh 셸은 Linux와 macOS에서,
위의 Wayland 프로그램은 Linux에서 실행됩니다.

macOS에서는 jpm 저장소 안에서 다음 명령을 실행하세요.

```sh
export JIHOOP="$(command -v jihoop)"
export JBUILD="$(command -v jbuild)"
jihoop fetch
jbuild build
out/jpm search folio
out/jpm install . --source --offline
export PATH="$HOME/.local/bin:$PATH"
jpm doctor
```

Windows에서는 jpm 저장소 안에서 PowerShell을 사용하세요.

```powershell
$env:JIHOOP = (Get-Command jihoop.exe).Source
$env:JBUILD = (Get-Command jbuild.exe).Source
$env:JPM_PREFIX = "$env:USERPROFILE\.local"
jihoop.exe fetch
jbuild.exe build
.\out\jpm.exe search folio
.\out\jpm.exe install . --source --offline
$env:Path = "$env:JPM_PREFIX\bin;$env:Path"
jpm.exe doctor
```

두 예제 모두 로컬 저장소에서 jpm을 설치합니다. 업데이트할 때도 이 저장소가 필요합니다.
`.jhps` 프로그램을 빌드하려면 Jihoop Script도 설치하세요. 빌드한 실행 파일을 다른 곳으로
옮길 때는 오프라인 검색에 필요한 [registry.jpm](registry.jpm)을 실행 파일 옆에 두세요.

## 바이너리와 소스 선택하기

`jihoop-lang` 프로그램을 설치하면 jpm은 요청한 Git 커밋을 확인하고 최신
GitHub 릴리스에서 그 커밋과 CPU, 운영체제에 맞는 패키지를 찾습니다.
`--tag`를 지정하면 해당 태그의 릴리스를 확인합니다. SHA-256, 압축 파일 내용,
패키지 이름과 커밋, 실행 파일의 아키텍처를 검증한 뒤 명령을 교체합니다.
바이너리 설치에는 소스 체크아웃, jbuild와 컴파일러가 필요 없습니다.
브랜치나 태그가 가리키는 커밋을 확인할 때는 Git을 사용합니다.

릴리스 파일 이름은 `이름-커밋-대상.tar.gz`이며 같은 이름에 `.sha256`을 붙인
검증 파일도 필요합니다. 대상은 `x86_64-linux`, `aarch64-linux`, `aarch64-macos`,
`x86_64-windows`입니다. jpm은 ELF, Mach-O, PE 헤더를 확인하고
[compress](https://github.com/jihoop-lang/compress)로 gzip 압축을 풉니다.
USTAR 안의 일반 파일과 디렉터리만 허용하며 압축 파일은 최대 64 MiB,
풀린 파일의 합은 최대 256 MiB입니다. 패키지를 설치할 때 별도의 tar나
체크섬 명령을 준비할 필요가 없습니다.

네 대상의 [jpm 릴리스 패키지](https://github.com/jihoop-lang/jpm/releases)에는 명령과 레지스트리가 들어 있습니다.
처음 설치할 때는 [웹사이트의 설치 파일](https://jihoop-lang.github.io/jpm/?lang=ko)을
사용하세요. 소스에서 프로그램을 빌드할 때 쓰는 jbuild와 Jihoop도 포함됩니다.
jpm 0.3.0을 소스에서 설치하려면 Jihoop 0.19.0과 jbuild 0.2.0 이상을 사용하세요.
이전 jbuild 버전은 [release.jbuild](release.jbuild)에서 데스크톱용 `target` 선언을 읽을 수 없습니다.

해당 빌드의 체크섬이 릴리스에 없으면 `jbuild stage`에 현재 컴퓨터용 설치
파일을 만들도록 요청합니다. 다운로드나 검증에 실패하면 설치를 중단하고 기존
명령을 유지합니다. 설치할 때나 패키지 하나를 업데이트할 때 방식을 선택할 수 있습니다.

```sh
jpm install folio --source
jpm info folio
jpm update folio --binary
```

`--binary`는 일치하는 릴리스가 있어야 합니다. `--source`는 릴리스를 조회하지
않습니다. 선택한 방식은 다음 업데이트에도 적용됩니다. 자동 선택으로 돌아가려면
`--auto`를 지정하세요. `jpm info 이름`에서 현재 설치 형태와 저장한 방식을
확인할 수 있습니다. 로컬 경로, 다른 Git 호스트, `--entry`로 지정한 파일과
`jlogs` 같은 추가 명령은 항상 소스에서 빌드합니다. `jihoop-script`처럼
저장소와 이름이 같은 기본 명령은 레지스트리와 패키지의 진입점이 일치하면
릴리스를 사용할 수 있습니다. Jihoop의 기존 릴리스는 형식이 달라 jpm이
소스에서 빌드합니다. 라이브러리는 소스 그대로 설치합니다.
jbuild는 프로그램의 `jihoop.jihoop`, `jihoop.lock`과
선택 사항인 `release.jbuild`를 사용하며 개발용 작업과 테스트 준비는 건너뜁니다.
[설치 파일 작성법](https://github.com/jihoop-lang/jbuild/blob/main/README.ko.md#프로그램-설치와-릴리스)을 참고하세요.

## Linux에서 소스 빌드하기

procfs가 있는 x86-64 또는 AArch64 리눅스와 UTF-8 터미널, Git, curl을 준비합니다.
jbuild는 [잠금 파일](jihoop.lock)에 기록된 컴파일러, tui와 compress를 사용합니다.
`JIHOOP`을 비워 두면 해당 컴파일러를 시드에서 빌드합니다. jpm으로 설치한
컴파일러가 오래됐다면 jpm을 업데이트하거나 GUI 프로그램을 설치할 때
`JIHOOP`으로 [최신 Jihoop 빌드](https://github.com/jihoop-lang/jihoop)를 지정하세요.

```sh
git clone https://github.com/jihoop-lang/jihoop.git
git clone https://github.com/jihoop-lang/jbuild.git
./jbuild/bootstrap
export PATH="$PWD/jbuild/out:$PWD/jihoop/out:$PATH"
git clone https://github.com/jihoop-lang/jpm.git
cd jpm
jbuild build
JPM_LANG=ko out/jpm
```

## 목록 화면 단축키

| 키 | 동작 |
| --- | --- |
| ↑ ↓ 또는 j k | 프로그램 선택 |
| Tab | 전체 목록과 설치 목록 전환 |
| / | 이름, 설명, 컴파일러 검색. Enter로 적용하고 Esc로 지웁니다. |
| a | 이름, 로컬 경로나 Git URL 입력 또는 붙여넣기 |
| s | 공개 프로젝트를 찾아 레지스트리 갱신 |
| Enter | 선택한 프로그램 설치 또는 업데이트 |
| 확인 화면에서 Tab | 릴리스를 받을 수 있는 프로그램의 설치 방식을 자동, 바이너리, 소스 순으로 전환 |
| r | 삭제 |
| y, n | 작업 확인, 취소 |
| x | 관리 화면을 닫고 선택한 프로그램 실행 |
| l | 한국어와 영어 전환 |
| ?, q | 도움말, 종료 |

## 프로젝트 의존성

`jpm init`으로 프로젝트를 만들고 `jpm deps`로 현재 프로젝트의 직접 의존성과 고정된 Git 커밋을 확인하세요. Jihoop 컴파일러와 같은 `jihoop.jihoop`과 `jihoop.lock`을 사용합니다.

두 명령줄 도구는 Jihoop의 패키지 파서, 의존성 해석, Git 체크아웃과 파일 갱신 코드를 공유합니다.
옆에 있는 Git 저장소에서 고정된 커밋을 가져올 때는 `jpm deps fetch --local libmath ../libmath`을,
선언한 Git 선택자에 맞춰 잠금 항목을 갱신할 때는 `jpm deps update libmath --local ../libmath`을
사용합니다. 나머지 Git 의존성은 캐시에 있어야 합니다.
`jpm deps path libmath`은 다운로드나 잠금 파일 변경 없이 프로젝트 의존성의
디렉터리를 출력합니다. jpm으로 설치한 사본의 위치는 `jpm path libmath`으로 조회하세요.

```sh
jpm init demo
cd demo
jpm deps add libmath
jpm deps
jpm deps fetch --offline
jpm deps path libmath
jpm deps update libmath
jpm deps remove libmath
```

`jpm deps add 이름`은 레지스트리, 설치된 패키지의 원본, `jihoop-lang/이름`
순으로 찾습니다. 디렉터리는 `jpm deps add helpers path ../helpers`,
Git은 `jpm deps add helpers git URL tag v1`로 지정할 수 있습니다.
다른 컴퓨터에서도 같은 커밋을 받도록 매니페스트와 잠금 파일을 함께 커밋하세요.

`jpm install`, `jpm update`, `jpm remove`는 사용자 계정의 설치를 관리합니다. `jpm doctor`로 관리 중인 실행 파일과 라이브러리 링크를 점검하세요. 로컬 소스에서 설치한 프로그램은 `jpm update 이름 --offline`으로 다시 빌드할 수 있습니다.

## jihoop-lang 레지스트리

아래 명령으로 GitHub에서 jpm을 설치하면 나중에 `jpm update jpm`으로
업데이트할 수 있습니다. 로컬 소스를 쓰려면 `out/jpm install .`로 설치하고
이 디렉터리를 보관하세요.

```sh
export PATH="$HOME/.local/bin:$PATH"
out/jpm install jpm
jpm sync
jpm search
jpm install folio
jpm run folio -- --version
jpm list
jpm info folio
jpm outdated
jpm update folio
jpm remove folio
```

`jpm sync`는 `jihoop-lang/jpm`의 main 브랜치에서 [registry.jpm](registry.jpm)을
받고, curl로 GitHub의 jihoop-lang 공개 저장소 루트에 `jihoop.jihoop`이 있는지
확인합니다. 포크와 보관 또는 비활성화된 저장소는 제외합니다. 레지스트리에서
한영 설명과 별칭, 두 컴파일러처럼 따로 지정한 진입점을 읽습니다. 새로 찾은
프로젝트는 저장소 이름과 기본 브랜치를 사용하며 진입점이 `mod.jhp`이면
소스 라이브러리로 취급합니다. 공식 목록은 `https://github.com/jihoop-lang/`
아래의 Git 저장소만 허용합니다.

`jpm sync`로 찾은 저장소에 실행 프로그램도 있다면
`jpm install 이름 --entry demo.jhp --name sample`로 설치할 수 있습니다.
`sample`을 업데이트해도 지정한 진입점이 유지되고, 레지스트리에는 저장소의
기본 진입점이 그대로 남습니다.

검색과 터미널 화면에는 마지막으로 갱신에 성공한 목록을 표시합니다.
갱신에 실패해도 이전 목록이 남습니다. 설치할 때는 미리 동기화할 필요가 없습니다.
`jpm install 이름`은 목록과 같은 이름의 로컬 경로를 확인한 뒤
`jihoop-lang/이름`을 찾습니다. 로컬 경로는 `./이름`, 조직 저장소는
`jihoop-lang/이름`으로 명시할 수 있습니다.

| 패키지 | 설치 내용 |
| --- | --- |
| `jihoop`, `jihoop-script` | 컴파일러와 표준 라이브러리, 오프라인 설명서 |
| `folio` | 기본 템플릿과 정적 파일을 포함한 사이트 생성기 |
| `jbuild` | 빌드 도구와 테스트 목록 |
| `jem` | Linux Wayland 환경에서 터미널을 함께 쓰는 [Jem 편집기](https://github.com/jihoop-lang/jem). 확장 기능을 사용하려면 `jihoop-script`를 설치하세요. |
| `jsh` | Linux와 macOS에서 파이프라인을 미리 볼 수 있는 [Jihoop 셸](https://github.com/jihoop-lang/jsh) |
| `jterm` | Wayland용 터미널 에뮬레이터 |
| `gui` | 한글 글꼴을 포함한 Vulkan 창과 그리기 예제 |
| `jway` | 전용 헤드리스 Wayland 컴포지터 |
| `tui` | 대화형 터미널 갤러리 |
| `jpm` | 패키지 매니저와 레지스트리 |
| `compress` | DEFLATE, zlib, gzip 압축 해제와 체크섬 계산 라이브러리 소스 |
| `image` | 이미지 파일을 RGBA 픽셀로 읽는 라이브러리 소스 |
| `libmath` | 검증된 수학 라이브러리 소스 |
| `jlogs`, `jsales`, `jtop` | HTTP 로그 분석, CSV 매출 집계, 단어 빈도 계산 도구 |

같은 이름의 명령이 이미 있으면 덮어쓰지 않습니다. Script 컴파일러가
없다면 `jpm install jihoop-script`로 설치하세요.

```sh
jpm install jtop
printf '사과 배 사과\n' | jpm run jtop
```

`jtop`은 입력을 읽고 `사과 2`와 `배 1`을 출력합니다.
설치할 때 컴파일하므로 실행할 때 컴파일러가 필요하지 않습니다.
`jpm run 이름 -- 인자`는 설치 경로가 PATH에 없어도 동작합니다.

`jpm install libmath`를 실행하면 jpm으로 설치한 컴파일러에서
`@libmath/`를 사용할 수 있습니다. 기존 컴파일러를 쓰는 프로젝트에서는
`jihoop add libmath path "$(jpm path libmath)"`로 연결하세요. 이 경로는
업데이트를 따라가는 로컬 경로입니다. 여러 컴퓨터에서 같은 버전을
쓰려면 [libmath 안내](https://github.com/jihoop-lang/libmath#use-the-package)를
참고하세요. tui 라이브러리의 소스 경로는 `jpm path tui`로 확인합니다.
바이너리만 설치해 소스가 없으면 먼저 `jpm update tui --source`를 실행하세요.

## 내 프로그램 설치하기

```sh
jpm install ./my-project
jpm install ./hello.jhp --name greet
jpm install ./report.jhps
jpm install https://github.com/jihoop-lang/tui.git --branch main
jpm run tui -- --version
```

디렉터리와 Git 저장소에서는 `jihoop.jihoop`의 이름, 버전과 진입점을
읽습니다. 원하는 파일은 `--entry 상대경로`로 지정합니다. 단일 파일의
기본 명령 이름은 확장자를 뺀 파일명입니다. `--name 이름`으로 바꿀 수
있습니다. 카탈로그와 이름이 같은 폴더는 `./이름`으로 지정하세요.

HTTPS 또는 절대 경로의 `file:///` Git URL을 지원합니다. 기본값은 원격
HEAD이며 `--branch`, `--tag`, `--rev` 중 하나로 선택할 수 있습니다.

`jpm outdated`는 설치된 커밋과 Git 브랜치, 태그 또는 기본 HEAD를 비교합니다.
버전 번호가 같아도 커밋이 바뀌면 새 소스를 받기 전에 한 줄씩 표시합니다.
`jpm update --all`은 커밋이 바뀐 패키지만 설치합니다. `jihoop`,
`jihoop-script`, `jbuild`도 바뀌었다면 이들부터 업데이트합니다. 두 명령 모두 로컬
경로와 `--rev`로 고정한 설치를 건너뜁니다. 한 패키지의 업데이트에 실패하면
기존 설치를 유지하고 나머지 작업을 계속한 뒤 0이 아닌 종료 코드를 돌려줍니다.

`jpm update 이름`은 브랜치나 태그의 현재 커밋을 확인하거나 로컬 소스를 다시
빌드합니다. 직접 지정한 `--entry`와 `--rev`는 그대로 유지합니다.
`--offline`을 붙이면 캐시된 바이너리를 다시 검증하고 소스 빌드에서는
캐시된 의존성을 사용합니다. 오프라인으로 Git 저장소를 처음 설치할 때는
캐시에 있는 커밋을 `--rev`로 지정하세요. 오프라인 업데이트에는 설치된 커밋을 씁니다.

일반 빌드와 마찬가지로 컴파일러가 의존성을 가져오고 잠금 파일을
기록할 수 있습니다. 설치한 명령은 내 계정의 권한으로 실행되므로
신뢰할 수 있는 패키지만 설치하세요.

## 설정

- `JPM_PREFIX`에 설치할 절대 경로를 지정합니다. 기본값은
  `$HOME/.local`입니다. Windows에서 HOME이 드라이브나 공유 폴더로 시작하는
  절대 경로가 아니면 `%USERPROFILE%\.local`을 사용합니다. `bin/`의 명령은
  `share/jpm/apps/이름/` 안의 프로그램을 실행합니다. Linux와 macOS는 심볼릭 링크를
  사용하고 설치 준비가 끝나면 디렉터리를 교체합니다. Windows에서는 `이름.exe`를
  실행기로 두고 변경 전에 체크섬을 확인합니다. 새 디렉터리를 옮길 때까지 이전 설치는
  백업으로 보관합니다. Windows에서 업데이트하거나 지울 때는 실행 중인 프로그램을
  먼저 종료하세요. 라이브러리는 `.path` 파일로 연결하므로 개발자 모드를 켤 필요가
  없습니다. `jpm path 이름`은 라이브러리 소스 경로를 출력합니다.
  삭제해도 원본과 `share/jpm/sources/`의 Git 캐시는 남습니다.
  소스 라이브러리가 이 캐시를 사용하므로 내용을 그대로 유지하세요.
  오프라인 설치에 쓸 검증된 파일은 `share/jpm/binaries/`에 보관합니다.
- `JBUILD`로 소스 설치에 쓸 빌드 도구를 지정합니다. 기본적으로 jpm 실행 파일 옆,
  jpm이 관리하는 jbuild, PATH 순으로 찾습니다.
- `JIHOOP`, `JIHOOP_SCRIPT`로 컴파일러를 지정할 수 있습니다. 기본적으로
  jpm이 관리하는 컴파일러, jpm 실행 파일 옆, PATH 순으로 찾습니다. `jbuild build`는 같은 상위 폴더에 있는
  두 컴파일러의 빌드도 인식합니다.
- `JPM_LANG=ko` 또는 `JPM_LANG=en`으로 패키지 목록, 연습과 Jihoop 프로젝트
  힌트의 언어를 선택합니다. 연습 명령에서 언어를 지정하면 그 설정을 우선합니다.
- `JPM_CATALOG`에 로컬 파일을 지정하면 기본 목록을 대체합니다.
  이때 목록에 없는 이름만 입력하면 GitHub를 자동으로 조회하지 않습니다.
  상대 경로는 목록 파일을 기준으로 해석합니다.

```text
app "hello" path "./hello.jhp" about "Say hello" ko "인사하기"
app "report" path "./tools" entry "sales.jhps" about "매출 집계"
app "palette" git "https://github.com/jihoop-lang/tui.git" branch "main"
library "helpers" path "./helpers" entry "mod.jhp"
```

[테스트 계획](build.jbuild)에 등록된 검사와 파일 위치는 `jbuild test --list`로 확인합니다.
`jbuild test --show install/rollback`로 준비 과정과 기대 결과를 읽은 뒤
`jbuild test install/rollback`로 한 항목을, `jbuild test install`로 묶음을 실행하세요.

로컬에서 웹사이트를 미리 볼 때는 이미 배포된 파일로 연결합니다. Pages CI는
Linux에서 네 개의 압축 파일을 만들고 체크섬과 내용, 실행 파일 형식을 검사합니다.
Apple Silicon용 jpm, jbuild, Jihoop도 이때 확인합니다. Windows에서는 추가로
Windows용 압축 파일을 `out/bundle`에 풀고 `jbuild test bundle/tools`를 실행합니다.

지원하는 모든 운영체제에서 `jbuild test portable`로 설치, 인자 전달, 실패 복구,
기존 명령 보호와 로컬 의존성을 확인합니다. 이 검사에는 셸이나 Jihoop Script가 필요 없습니다.
Linux에서 Jihoop Script로 `jbuild test`를 실행하면 임시 설치 경로에서 명령줄과 로컬 Git,
패키지 업데이트를 검사합니다. 터미널 테스트에는 tui의 [공용 PTY 도구](https://github.com/jihoop-lang/tui/tree/main/testing)를 사용합니다.

`jbuild test release`는 로컬 Git 저장소와 모의 다운로드를 사용합니다.
옆에 jterm, gui, tui, image, compress 저장소가 있으면 `jbuild test workspace/jterm`으로
jway 없이 깨끗한 Git 저장소에서 jterm을 설치하고 오프라인으로 다시 빌드합니다.
`jbuild test workspace/installer`는 로컬에서 따로 복사한 개발 도구로 같은 과정을
확인합니다. Pages CI에서는 실제 웹 설치기에 포함된 도구를 씁니다.

[Apache 2.0 라이선스](LICENSE) · [외부 라이브러리 고지](NOTICE)
