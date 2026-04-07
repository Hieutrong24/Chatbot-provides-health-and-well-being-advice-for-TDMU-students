# Tong hop cap nhat frontend

## Trang da co va da noi route
- SplashPage
- WelcomePage
- PrivacyNoticePage
- ConsentPage
- LoginPage
- RegisterPage
- ForgotPasswordPage
- ResetPasswordPage
- VerifyEmailPage
- ChangePasswordPage
- AccountSessionsPage
- HomePage
- ChatPage
- MoodCheckinPage
- MoodHistoryPage
- ResourceListPage
- ResourceDetailPage
- WellbeingAssessmentPage
- WellbeingResultPage
- EmergencySupportPage
- ProfilePreferencesPage
- SettingsPage

## Phan da bo sung o lan dong bo nay
- Bo sung `domain/data` cho `home`, `emergency_support`, `profile_preferences`, `settings`, `splash`
- Bo sung `remote datasource + model + usecase` cho `mood_tracker`, `resources`, `wellbeing`
- Bo sung them `domain entity/usecase` cho cac flow `auth_session` lien quan den:
  - forgot password
  - reset password
  - verify email
  - change password
  - account sessions
- Cap nhat `injector.dart` de dang ky day du repository, datasource, usecase moi

## Dong bo voi backend/gateway/db
- `resources` uu tien lay du lieu tu `GET /knowledge/articles` va `GET /knowledge/articles/{id}`
- `mood_tracker` uu tien dong bo qua `POST /mood/entries` va `GET /mood/entries`
- `home` va `wellbeing` uu tien lay insight tu `GET /wellbeing/insights`
- `auth_session` dong bo voi nhom endpoint `auth/*` cua API Gateway
- `emergency_support` va `profile_preferences` hien duoc to chuc dung cau truc, nhung backend/gateway chua co endpoint phu hop nen dang dung local datasource an toan

## Luu y
- Ban nay uu tien “backend first, local safe fallback” cho cac feature da co endpoint o gateway
- Khong noi sai vao endpoint chua co trong gateway de tranh lech hop dong frontend/backend
