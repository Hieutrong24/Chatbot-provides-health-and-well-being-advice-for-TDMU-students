import 'dart:convert';

import 'package:uuid/uuid.dart';

import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/secure_storage_service.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../../domain/entities/session_entity.dart';
import '../models/auth_session_persisted_model.dart';
import '../models/auth_user_model.dart';

class SessionLocalDataSource {
  SessionLocalDataSource();

  final SharedPrefsService _prefs = sl<SharedPrefsService>();
  final SecureStorageService _secureStorage = sl<SecureStorageService>();
  final Uuid _uuid = const Uuid();

  Future<SessionEntity> createAnonymousSession() async {
    final existingAnonymousSessionId = await _prefs.getString(StorageKeys.sessionId);
    final anonymousSessionId = existingAnonymousSessionId != null &&
            existingAnonymousSessionId.trim().isNotEmpty
        ? existingAnonymousSessionId.trim()
        : _uuid.v4();

    if (existingAnonymousSessionId == null || existingAnonymousSessionId.trim().isEmpty) {
      await _prefs.setString(StorageKeys.sessionId, anonymousSessionId);
    }

    return SessionEntity(
      sessionId: anonymousSessionId,
      createdAt: DateTime.now(),
      isAuthenticated: false,
    );
  }

  Future<void> saveAuthenticatedSession(AuthSessionPersistedModel model) async {
    await _prefs.setString(StorageKeys.authSessionId, model.sessionId);
    await _prefs.setString(StorageKeys.authUser, jsonEncode(model.user.toJson()));
    await _prefs.setString(StorageKeys.authTokenType, model.tokenType);
    await _prefs.setString(
      StorageKeys.authExpiresAt,
      model.expiresAt.toUtc().toIso8601String(),
    );
    await _secureStorage.write(
      key: StorageKeys.authAccessToken,
      value: model.accessToken,
    );

    final refreshToken = model.refreshToken?.trim();
    if (refreshToken != null && refreshToken.isNotEmpty) {
      await _secureStorage.write(
        key: StorageKeys.authRefreshToken,
        value: refreshToken,
      );
    } else {
      await _secureStorage.delete(key: StorageKeys.authRefreshToken);
    }
  }

  Future<void> saveSessionEntity(SessionEntity session) async {
    if (!session.isAuthenticated) {
      await _prefs.setString(StorageKeys.sessionId, session.sessionId);
      return;
    }

    final authUser = AuthUserModel(
      id: session.userId ?? '',
      email: session.email ?? '',
      fullName: session.fullName ?? '',
      role: session.role ?? 'user',
      isActive: true,
      createdAt: session.createdAt,
      isEmailVerified: false,
    );

    final persisted = AuthSessionPersistedModel(
      sessionId: session.sessionId,
      user: authUser,
      accessToken: session.accessToken ?? '',
      tokenType: session.tokenType ?? 'bearer',
      expiresAt: session.expiresAt ?? DateTime.now().toUtc().add(const Duration(hours: 1)),
      refreshToken: await _secureStorage.read(key: StorageKeys.authRefreshToken),
    );
    await saveAuthenticatedSession(persisted);
  }

  Future<SessionEntity?> restoreSession() async {
    final authSessionId = await _prefs.getString(StorageKeys.authSessionId);
    final userJson = await _prefs.getString(StorageKeys.authUser);
    final tokenType = await _prefs.getString(StorageKeys.authTokenType);
    final expiresAtRaw = await _prefs.getString(StorageKeys.authExpiresAt);
    final accessToken = await _secureStorage.read(key: StorageKeys.authAccessToken);
    final refreshToken = await _secureStorage.read(key: StorageKeys.authRefreshToken);

    final hasAuthenticatedSession = authSessionId != null &&
        authSessionId.trim().isNotEmpty &&
        userJson != null &&
        userJson.trim().isNotEmpty &&
        accessToken != null &&
        accessToken.trim().isNotEmpty;

    if (hasAuthenticatedSession) {
      final expiresAt = DateTime.tryParse(expiresAtRaw ?? '')?.toUtc() ??
          DateTime.now().toUtc().add(const Duration(hours: 1));

      if (expiresAt.isBefore(DateTime.now().toUtc().add(const Duration(seconds: 15)))) {
        await clearSession();
      } else {
        final user = AuthUserModel.fromJson(
          jsonDecode(userJson!) as Map<String, dynamic>,
        );

        final persistedModel = AuthSessionPersistedModel(
          sessionId: authSessionId!.trim(),
          user: user,
          accessToken: accessToken.trim(),
          tokenType: (tokenType ?? 'bearer').trim(),
          expiresAt: expiresAt,
          refreshToken: refreshToken?.trim(),
        );

        return persistedModel.toSessionEntity();
      }
    }

    final anonymousSessionId = await _prefs.getString(StorageKeys.sessionId);
    if (anonymousSessionId == null || anonymousSessionId.trim().isEmpty) {
      return null;
    }

    return SessionEntity(
      sessionId: anonymousSessionId.trim(),
      createdAt: DateTime.now(),
      isAuthenticated: false,
    );
  }

  Future<void> clearSession() async {
    await _prefs.remove(StorageKeys.authSessionId);
    await _prefs.remove(StorageKeys.authUser);
    await _prefs.remove(StorageKeys.authTokenType);
    await _prefs.remove(StorageKeys.authExpiresAt);
    await _secureStorage.delete(key: StorageKeys.authAccessToken);
    await _secureStorage.delete(key: StorageKeys.authRefreshToken);
  }
}
