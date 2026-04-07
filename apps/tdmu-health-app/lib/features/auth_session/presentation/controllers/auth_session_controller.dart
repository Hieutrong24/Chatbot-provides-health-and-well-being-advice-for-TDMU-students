import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/session_entity.dart';
import '../../domain/usecases/login.dart';
import '../../domain/usecases/register.dart';
import '../../domain/usecases/restore_session.dart';

class AuthSessionState {
  const AuthSessionState({
    this.isLoading = false,
    this.isRegisterMode = false,
    this.errorMessage,
    this.session,
  });

  final bool isLoading;
  final bool isRegisterMode;
  final String? errorMessage;
  final SessionEntity? session;

  AuthSessionState copyWith({
    bool? isLoading,
    bool? isRegisterMode,
    String? errorMessage,
    SessionEntity? session,
    bool clearError = false,
    bool clearSession = false,
  }) {
    return AuthSessionState(
      isLoading: isLoading ?? this.isLoading,
      isRegisterMode: isRegisterMode ?? this.isRegisterMode,
      errorMessage: clearError ? null : (errorMessage ?? this.errorMessage),
      session: clearSession ? null : (session ?? this.session),
    );
  }
}

class AuthSessionController extends StateNotifier<AuthSessionState> {
  AuthSessionController({Login? loginUseCase, Register? registerUseCase})
      : _login = loginUseCase ?? sl<Login>(),
        _register = registerUseCase ?? sl<Register>(),
        super(const AuthSessionState());

  final Login _login;
  final Register _register;

  void setRegisterMode(bool value) {
    state = state.copyWith(isRegisterMode: value, clearError: true);
  }

  Future<bool> login({required String email, required String password}) async {
    state = state.copyWith(isLoading: true, clearError: true);
    try {
      final session = await _login(email: email, password: password);
      state = state.copyWith(
        isLoading: false,
        session: session,
        clearError: true,
      );
      return true;
    } catch (error) {
      state = state.copyWith(
        isLoading: false,
        errorMessage: _normalizeError(error),
      );
      return false;
    }
  }

  Future<bool> register({
    required String fullName,
    required String email,
    required String password,
  }) async {
    state = state.copyWith(isLoading: true, clearError: true);
    try {
      await _register(
        fullName: fullName,
        email: email,
        password: password,
      );
      state = state.copyWith(
        isLoading: false,
        clearError: true,
        clearSession: true,
      );
      return true;
    } catch (error) {
      state = state.copyWith(
        isLoading: false,
        errorMessage: _normalizeError(error),
      );
      return false;
    }
  }

  void clearError() {
    state = state.copyWith(clearError: true);
  }

  String _normalizeError(Object error) {
    final raw = error.toString();
    if (raw.startsWith('Exception: ')) {
      return raw.substring('Exception: '.length);
    }
    return raw;
  }
}

final currentSessionProvider = FutureProvider<SessionEntity?>((ref) async {
  return sl<RestoreSession>().call();
});

final authSessionControllerProvider =
StateNotifierProvider.autoDispose<AuthSessionController, AuthSessionState>(
      (ref) => AuthSessionController(),
);
