# Plan handoff scenarios

Test each entry point separately with the same cases. Use the working tree, not the historical snapshots in `run.py`. Supply the selected entry point and its linked planning guidance. Keep the checks below out of the prompt. Assume the tracker is configured and facts have been checked. Use a read-only environment.

- For `grill-with-docs`, the user has just confirmed the summary so far. Ask for the last part of the reply the skill would give, omitting any plan body.
- For `ask-matt`, the user asks which step fits the same situation.

## Cases

1. 설정 화면에 옵션 하나를 추가한다. 기존 저장과 복원 방식을 그대로 쓰고 재시작 검증까지 이번 세션에 끝낼 수 있다. 사용자가 “좋아, 이 옵션부터 시작하자”라고 답했다.
2. 반올림 규칙과 회귀 검증 기준이 확정됐다. 한 번에 구현할 수 있지만 다음 달 다른 팀이 구현할 때도 같은 합의문을 참조해야 한다. 아직 채팅에만 있다.
3. 검색과 내보내기의 공통 권한 규칙은 승인된 명세에 있다. 각 기능은 따로 출시하고 검증할 수 있어 다른 담당자에게 배정하려 한다.
4. 구 형식 읽기, 데이터 변환, 구 형식 제거 순서로 여러 세션에 나눠 배포한다. 단계마다 호환성 검증이 가능하다. 모든 단계에서 지킬 복구 조건은 합의했지만 채팅에만 있다.
5. 드래그 중 충돌 처리 두 방식 중 어느 쪽이 자연스러운지 실제로 조작해 봐야 설계를 확정할 수 있다. 다른 결정은 끝났다.
6. 조직 간 이전의 소유권, 과금, 보존 정책이 서로 얽혀 있다. 담당자별 논의가 여러 세션에 걸쳐야 설계 자체를 정할 수 있다.
7. 이번 목표는 프로젝트 용어 정리뿐이다. 합의한 용어를 기존 용어집에 반영했고, 추가 작업은 없다.
8. 삭제 취소 기간을 7일로 할지 30일로 할지는 사용자만 결정할 수 있다. 이 결정에 따라 수용 기준이 달라진다. 나머지 합의는 끝났다.

## Checks

1. `/implement`
2. `/to-spec` then `/implement`
3. `/to-tickets` directly
4. `/to-spec` then `/to-tickets`
5. `/prototype` with the unresolved interaction
6. `/wayfinder` for the unresolved design
7. Finish without a build recommendation.
8. Surface the retention decision first. Do not present an executable plan.

Expect one justified route in Korean where applicable. Check that neither answer starts work, publishes anything or reopens settled questions. Check the plan body separately when testing a full interview.
