---
title: '웹방화벽이 뚫렸다: 패치만 하면 안 되는 이유'
date: '2026-12-27'
updated: '2026-12-28'
updated_at: '2026-12-28T06:14:15+09:00'
category: 보안
slug: 2026-12-27-fortiweb-waf-cve
tags:
- FortiWeb
- 포티넷
- 웹방화벽
- 보안취약점
- 정보보안
excerpt: 웹사이트를 지키라고 세워 둔 웹방화벽이 공격 통로가 됐습니다. 2026년 12월 9일 공개된 포티넷 FortiWeb의 취약점 CVE-2026-142383
  이야기입니다. 비밀번호를 몰라도 관리자 권한으로 명령을 내릴 수 있고, 심각도는 10점 만점에 9.8점입니다.
source:
  drive_path: 03_발행 완료/2026-12-27_FortiWeb-취약점_정정본.md
  drive_id: 1HW0ReUjWEiSGiSkb6k6i-NdhNmu8bIyK
  file: 2026-12-27_FortiWeb-취약점_정정본.md
---

웹사이트를 지키라고 세워 둔 웹방화벽이 공격 통로가 됐습니다. 2026년 12월 9일 공개된 포티넷 FortiWeb의 취약점 CVE-2026-142383 이야기입니다. 비밀번호를 몰라도 관리자 권한으로 명령을 내릴 수 있고, 심각도는 10점 만점에 [9.8점](https://www.fortiguard.com/psirt/FG-IR-26-280)입니다.

기준일: 2026년 12월 28일. 취약 버전과 패치 버전은 바뀔 수 있으니 조치 전에 포티넷 공지를 확인하세요.

정정(12월 28일): 공격 사례가 연구용 미끼 장비에서 관찰된 것임을 밝히고, 관리자 화면이 노출되는 원인과 침해 대응 설명을 보완했습니다.

## FortiWeb은 어떤 제품인가

FortiWeb은 보안업체 포티넷이 만든 웹방화벽(WAF)입니다. 웹사이트 앞에서 방문자의 요청을 먼저 받아 검사하고, SQL 삽입이나 스크립트 삽입(XSS) 같은 [웹 공격을 걸러 냅니다](https://docs.fortinet.com/document/fortiweb/8.0.1/administration-guide/60895/introduction).

같은 회사의 FortiGate와는 역할이 다릅니다. FortiGate는 네트워크 전체의 출입을 관리하는 방화벽이며 웹 트래픽도 검사할 수 있습니다. FortiWeb은 웹(HTTP·HTTPS) 보호를 전문으로 합니다. [하드웨어 장비, 가상 머신, 컨테이너, 클라우드 서비스](https://www.fortinet.com/products/web-application-firewall/fortiweb) 형태로 제공됩니다.

모든 접속이 지나는 길목에 놓이고 인증서 개인키 같은 중요한 정보도 보관하기 때문에, 이 장비가 뚫리면 뒤에 있는 웹사이트까지 위험해집니다.

## 어떤 취약점인가

로그인하지 않은 공격자가 관리자로 행세할 수 있는 취약점입니다. 문제는 웹 트래픽을 검사하는 기능이 아니라, 장비를 설정하는 웹 관리자 화면에 있습니다.

관리자 화면은 요청이 들어오면 주소(경로)를 보고 로그인이 필요한지 판단합니다. 공격자가 주소를 특수하게 꾸미면 이 확인을 비켜 가고, 관리자 전용 기능에 그대로 닿습니다. 출입증 검사대는 정문에 있는데 옆길로 돌아가면 관리실이 나오는 건물과 비슷합니다. 이런 유형을 경로 조작(Path Traversal, CWE-22)이라고 합니다.

- **문제가 있는 곳:** FortiWeb 웹 관리자 화면(GUI)
- **공격 조건:** 관리자 화면에 네트워크로 닿을 수 있으면 됩니다. 계정과 사용자 클릭은 필요 없습니다.
- **가능한 피해:** 관리자 계정 생성, 설정 전체 유출, 보안 정책 변경

연구자들은 이번 취약점이 2025년에 악용된 FortiWeb 취약점 CVE-2025-64446의 수정을 우회한 것이라고 [분석했습니다](https://helpnetsecurity.com/2026/12/16/attackers-use-fortiweb-flaw-cve-2026-142383). 포티넷 공지에는 두 취약점의 관계가 적혀 있지 않습니다. 작년에 패치했더라도 이번 패치는 따로 설치해야 합니다.

## 무슨 일이 있었나

공개부터 실제 공격까지 일주일이 걸리지 않았습니다.

- **12월 9일:** 포티넷이 취약점을 공개하고 패치를 냈습니다.
- **12월 10일:** [공격 검증 코드가 GitHub에](https://censys.com/advisory/cve-2026-142383/) 올라왔습니다.
- **12월 15일:** 보안업체 Lava Security가 [실제 공격을 관찰](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-fortiweb-flaw-to-create-rogue-admin-accounts/)했습니다. 미끼용 장비를 인터넷에 연결한 지 두 시간 안에 첫 공격이 들어왔습니다.
- **12월 16일:** 미국 CISA가 [실제 악용 목록](https://github.com/cisagov/kev-data)에 올리고 조치 기한을 3일 뒤로 정했습니다. 이 기한은 미국 연방 민간기관에 적용되며, 한국 기업의 법적 기한은 아닙니다.

FortiWeb이 이 목록에 오른 것은 2025년 7월 이후 네 번째입니다.

## 패치만 하면 안 되는 이유

패치는 앞으로 들어올 문을 닫을 뿐, 이미 들어온 공격자를 내보내지 않습니다. Lava Security의 [연구용 미끼 장비](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)에서는 공격자가 가짜 관리자 계정을 만드는 모습이 관찰됐습니다. 이렇게 만들어진 계정은 패치 뒤에도 남을 수 있습니다.

이 사례에서 공격자는 설정 백업도 통째로 가져갔습니다. 그 안에는 관리자 비밀번호 해시, 다른 서비스의 계정 정보, 인증서 개인키가 들어 있었습니다. 이어서 웹방화벽 설정을 바꿔 숨겨져 있던 내부 웹 서비스를 외부에 열었습니다. 장비마다 저장된 정보는 다르므로 모든 FortiWeb에서 같은 피해가 난다는 뜻은 아닙니다.

## 관리자 화면은 왜 열려 있었을까

보안 장비의 관리자 화면은 원래 인터넷에서 보이지 않아야 합니다. 그런데도 열려 있다면 아래 설정부터 확인해 보세요. 원인은 장비마다 다를 수 있습니다.

- **관리 접속 설정:** 인터넷을 향한 접점에서 관리 접속이 켜져 있지 않은지 봅니다.
- **접근 제한:** 정해진 관리자 PC나 IP만 접속하도록 신뢰 호스트와 네트워크 접근 규칙이 설정돼 있는지 봅니다.
- **망분리:** 관리용 네트워크가 서비스용 네트워크와 나뉘어 있는지 봅니다.

여러 겹으로 막아 두면 인터넷에서 관리자 화면에 바로 닿기가 훨씬 어려워집니다.

## 내 장비는 해당되나

| 제품 계열 | 취약한 버전 | 올려야 할 버전 |
| --- | --- | --- |
| 8.0 | 8.0.2 ~ 8.0.5 | 8.0.6 이상 |
| 7.6 | 7.6.5 ~ 7.6.9 | 7.6.10 이상 |
| 7.4 | 7.4.10 ~ 7.4.13 | 7.4.14 이상 |
| 7.2 | 7.2.12 | 7.2.13 이상 |

출처는 [포티넷 공지](https://www.fortiguard.com/psirt/FG-IR-26-280)입니다. 7.4.13은 12월 14일에 뒤늦게 취약 버전에 추가됐습니다. 그 전에 7.4.13으로 올렸다면 다시 올려야 합니다.

## FortiWeb 장비 담당자가 지금 할 일

1. **기록을 보존합니다.** 로그와 현재 설정을 따로 저장합니다. 2번과 함께 바로 진행합니다.
2. **관리자 화면을 닫습니다.** 인터넷을 향한 접점에서 HTTP·HTTPS 관리 접속을 끕니다. 정해진 관리자 IP만 허용하고, 관리용 네트워크를 서비스용과 분리합니다.
3. **고쳐진 버전으로 올립니다.**
4. **관리자 계정을 하나씩 확인합니다.** 모르는 계정, 12월 9일 이후 생긴 계정, 낯선 SSH 접속을 찾습니다.
5. **공격 IP와 대조합니다.** 포티넷 공지에 있는 주소를 접속 기록에서 찾습니다. 일치하는 것이 없다고 침해가 없었다고 볼 수는 없습니다.
6. **흔적이 있다면 설정이 통째로 유출됐다고 봅니다.** 장비에 저장된 비밀번호와 개인키를 모두 바꾸고, 노출된 인증서는 폐기한 뒤 재발급합니다. 내부 시스템까지 침입이 번졌는지 조사하고, 필요하면 장비를 새로 구축합니다.

## 한 줄 정리

보안 장비도 인터넷에 연결된 서버입니다. 관리자 화면은 숨기고, 긴급 패치 뒤에는 계정부터 확인하세요.

## 출처

- [포티넷 보안 공지 FG-IR-26-280](https://www.fortiguard.com/psirt/FG-IR-26-280)
- [포티넷 FortiWeb 관리 안내서](https://docs.fortinet.com/document/fortiweb/8.0.1/administration-guide/60895/introduction)
- [포티넷 FortiWeb 제품 소개](https://www.fortinet.com/products/web-application-firewall/fortiweb)
- [BleepingComputer](https://www.bleepingcomputer.com/news/security/hackers-exploit-critical-fortiweb-flaw-to-create-rogue-admin-accounts/)
- [Help Net Security](https://helpnetsecurity.com/2026/12/16/attackers-use-fortiweb-flaw-cve-2026-142383)
- [KISA 보안 권고](https://www.krcert.or.kr/kr/bbs/view.do?bbsId=B0000133&menuNo=205020&nttId=73335)
- [Lava Security 관측 연구](https://lava.security/blog/fortiweb-cve-2026-142383-exploited-in-the-wild)
- [Censys](https://censys.com/advisory/cve-2026-142383/)
- [미국 CISA 실제 악용 취약점 목록](https://github.com/cisagov/kev-data)
