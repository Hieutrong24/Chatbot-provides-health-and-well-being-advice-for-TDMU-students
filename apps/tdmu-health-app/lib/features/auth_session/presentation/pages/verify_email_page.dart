import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../../../core/widgets/app_button.dart';
import '../../domain/usecases/confirm_verification.dart';
import '../../domain/usecases/load_current_user.dart';
import '../../domain/usecases/send_verification_email.dart';
import '../controllers/auth_session_controller.dart';

class VerifyEmailPage extends ConsumerStatefulWidget {
  const VerifyEmailPage({super.key});

  @override
  ConsumerState<VerifyEmailPage> createState() => _VerifyEmailPageState();
}

class _VerifyEmailPageState extends ConsumerState<VerifyEmailPage> {
  final _tokenController = TextEditingController();
  bool _isSending = false;
  bool _isConfirming = false;
  String? _message;
  String? _error;

  @override
  void dispose() {
    _tokenController.dispose();
    super.dispose();
  }

  Future<void> _sendVerification() async {
    final session = await ref.read(currentSessionProvider.future);
    setState(() {
      _isSending = true;
      _message = null;
      _error = null;
    });
    try {
      await sl<SendVerificationEmail>()(email: session?.email);
      if (!mounted) {
        return;
      }
      setState(() {
        _isSending = false;
        _message = 'Email xác minh đã được gửi hoặc chuẩn bị thành công.';
      });
    } catch (error) {
      if (!mounted) {
        return;
      }
      setState(() {
        _isSending = false;
        _error = _normalizeError(error);
      });
    }
  }

  Future<void> _confirmVerification() async {
    final token = _tokenController.text.trim();
    if (token.isEmpty) {
      setState(() => _error = 'Vui lòng nhập token xác minh.');
      return;
    }

    setState(() {
      _isConfirming = true;
      _message = null;
      _error = null;
    });

    try {
      await sl<ConfirmVerification>()(token: token);
      await sl<LoadCurrentUser>()();
      ref.invalidate(currentSessionProvider);
      if (!mounted) {
        return;
      }
      setState(() {
        _isConfirming = false;
        _message = 'Email đã được xác minh thành công.';
      });
    } catch (error) {
      if (!mounted) {
        return;
      }
      setState(() {
        _isConfirming = false;
        _error = _normalizeError(error);
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final sessionAsync = ref.watch(currentSessionProvider);

    return Scaffold(
      appBar: AppBar(title: const Text('Xác minh email')),
      body: sessionAsync.when(
        data: (session) => ListView(
          padding: const EdgeInsets.all(16),
          children: [
            Text(session?.email ?? 'Chưa có email tài khoản để hiển thị.'),
            const SizedBox(height: 16),
            AppButton(
              label: 'Gửi email xác minh',
              isLoading: _isSending,
              icon: Icons.send_rounded,
              onPressed: _sendVerification,
            ),
            const SizedBox(height: 16),
            TextField(
              controller: _tokenController,
              decoration: const InputDecoration(
                labelText: 'Token xác minh',
                hintText: 'Nhập token bạn nhận được qua email',
              ),
            ),
            const SizedBox(height: 16),
            AppButton(
              label: 'Xác nhận token',
              isLoading: _isConfirming,
              icon: Icons.verified_rounded,
              onPressed: _confirmVerification,
            ),
            const SizedBox(height: 16),
            if (_message != null) Text(_message!, style: const TextStyle(color: Colors.green)),
            if (_error != null) Text(_error!, style: const TextStyle(color: Colors.red)),
          ],
        ),
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, _) => Center(child: Text('$error')),
      ),
    );
  }

  String _normalizeError(Object error) {
    final raw = error.toString();
    return raw.startsWith('Exception: ') ? raw.substring('Exception: '.length) : raw;
  }
}
