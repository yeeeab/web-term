# Focus Tracker API Design

## 1. 개요

본 문서는 **Focus Tracker** 서비스의 백엔드 API 구조와 설계 내용을 정리한 문서이다.
Focus Tracker는 사용자의 **집중 루틴 관리**, **집중 세션 기록**, **통계 조회**를 주요 기능으로 제공하는 서비스이며,
FastAPI 기반의 REST API 형태로 구현되었다.

* Base URL: `http://<SERVER_IP>:10031`
* API Prefix: `/api/v1`
* Data Format: JSON
* 인증 방식: JWT (Access / Refresh Token)

---

## 2. 인증 및 권한 관리

### 2.1 인증 방식

API 인증은 JWT(Json Web Token)를 사용한다.
로그인 시 Access Token과 Refresh Token이 발급되며,
Access Token은 요청 Header에 포함하여 사용한다.

```http
Authorization: Bearer <access_token>
```

### 2.2 토큰 정책

| 구분            | 설명          | 만료 시간 |
| ------------- | ----------- | ----- |
| Access Token  | API 요청용     | 30분   |
| Refresh Token | Access 재발급용 | 14일   |

---

## 3. 인증(Auth) API

### POST `/api/v1/auth/register`

회원가입을 수행한다.

**Request**

```json
{
  "email": "user@example.com",
  "password": "password123",
  "nickname": "tester"
}
```

**Response**

```json
{
  "accessToken": "string",
  "refreshToken": "string",
  "tokenType": "Bearer"
}
```

---

### POST `/api/v1/auth/login`

이메일과 비밀번호를 이용해 로그인한다.

---

### POST `/api/v1/auth/refresh`

Refresh Token을 이용해 Access Token을 재발급한다.

---

### POST `/api/v1/auth/logout`

로그아웃 처리 (서버 상태 저장 없음)

---

## 4. 사용자(User) API

### GET `/api/v1/users/me`

현재 로그인한 사용자 정보를 조회한다.

**Response**

```json
{
  "id": 1,
  "email": "user@example.com",
  "nickname": "tester",
  "role": "USER",
  "status": "ACTIVE"
}
```

---

### PATCH `/api/v1/users/me`

닉네임을 수정한다.

---

### PATCH `/api/v1/users/me/password`

비밀번호를 변경한다.

---

## 5. 루틴(Routine) API

### POST `/api/v1/routines`

집중 루틴을 생성한다.

---

### GET `/api/v1/routines`

루틴 목록을 조회한다.
페이지네이션 및 검색 기능을 제공한다.

**Query Parameters**

* `page`
* `size`
* `sort`
* `keyword`
* `isActive`

---

### GET `/api/v1/routines/{id}`

루틴 단건 조회

---

### PATCH `/api/v1/routines/{id}`

루틴 정보 수정

---

### DELETE `/api/v1/routines/{id}`

루틴 삭제

---

### POST `/api/v1/routines/{id}/activate`

루틴 활성화

---

### POST `/api/v1/routines/{id}/deactivate`

루틴 비활성화

---

## 6. 집중 세션(Session) API

### POST `/api/v1/routines/{routineId}/sessions/start`

집중 세션 시작

---

### POST `/api/v1/sessions/{sessionId}/stop`

집중 세션 종료

---

### GET `/api/v1/sessions/{sessionId}`

집중 세션 단건 조회

---

### GET `/api/v1/sessions`

집중 세션 목록 조회

---

### DELETE `/api/v1/sessions/{sessionId}`

집중 세션 삭제

---

## 7. 통계(Statistics) API

### GET `/api/v1/stats/summary`

전체 집중 통계 요약 조회

**Response**

```json
{
  "totalSessions": 10,
  "totalMinutes": 320,
  "avgFocusScore": 4.2
}
```

---

### GET `/api/v1/stats/daily`

일별 집중 통계 조회

---

### GET `/api/v1/stats/routines/top`

가장 많이 사용된 루틴 통계 조회

---

## 8. 관리자(Admin) API

관리자 권한이 필요한 API이다.

### PATCH `/api/v1/admin/users/{userId}/deactivate`

사용자 비활성화

---

### PATCH `/api/v1/admin/users/{userId}/promote`

관리자 권한 부여

---

### PATCH `/api/v1/admin/routines/{routineId}/force-archive`

루틴 강제 종료

---

## 9. 에러 응답 형식

모든 에러는 아래 형식으로 반환된다.

```json
{
  "code": "ERROR_CODE",
  "message": "에러 메시지",
  "details": {}
}
```

---

## 10. 보안 및 기타 사항

* 비밀번호는 bcrypt로 해싱하여 저장
* JWT 기반 인증 및 Role 기반 접근 제어
* SlowAPI를 이용한 요청 제한(Rate Limit) 적용

---

## 11. 마무리

Focus Tracker API는 실제 사용 시나리오를 고려하여
기능 단위로 명확하게 분리된 구조를 갖도록 설계되었다.
확장성과 유지보수를 고려한 REST API 구조를 목표로 구현하였다.
