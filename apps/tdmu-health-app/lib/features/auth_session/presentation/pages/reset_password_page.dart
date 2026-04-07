import 'package:flutter/material.dart';

import '../../../../core/di/injector.dart';
import '../../../../core/widgets/app_button.dart';
import '../../domain/usecases/reset_password.dart';

class ResetPasswordPage extends StatefulWidget {
  const ResetPasswordPage({super.key});

  @override
  State<ResetPasswordPage> createState() => _ResetPasswordPageState();
}

class _ResetPasswordPageState extends State<ResetPasswordPage> {
  final _formKey = GlobalKey<FormState>();
  final _tokenController = TextEditingController();
  final _passwordController = TextEditingController();
  final _confirmPasswordController = TextEditingController();
  bool _isLoading = false;
  String? _message;
  String? _error;

  @override
  void dispose() {
    _tokenController.dispose();
    _passwordController.dispose();
    _confirmPasswordController.dispose();
    super.dispose();
  }

  Future<void> _submit() async {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    setState(() {
      _isLoading = true;
      _message = null;
      _error = null;
    });

    try {
      await sl<ResetPassword>()(
        token: _tokenController.text.trim(),
        newPassword: _passwordController.text,
      );
      if (!mounted) {
        return;
      }
      setState(() {
        _isLoading = false;
        _message = 'Mật khẩu đã được đặt lại thành công.';
      });
    } catch (error) {
      if (!mounted) {
        return;
      }
      setState(() {
        _isLoading = false;
        _error = _normalizeError(error);
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Đặt lại mật khẩu')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Form(
          key: _formKey,
          child: Column(
            children: [
              TextFormField(
                controller: _tokenController,
                decoration: const InputDecoration(labelText: 'Token xác thực'),
                validator: (value) => (value == null || value.trim().isEmpty) ? 'Vui lòng nhập token' : null,
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _passwordController,
                obscureText: true,
                decoration: const InputDecoration(labelText: 'Mật khẩu mới'),
                validator: (value) => (value == null || value.length < 8) ? 'Tối thiểu 8 ký tự' : null,
              ),
              const SizedBox(height: 12),
              TextFormField(
                controller: _confirmPasswordController,
                obscureText: true,
                decoration: const InputDecoration(labelText: 'Xác nhận mật khẩu'),
                validator: (value) => value != _passwordController.text ? 'Mật khẩu xác nhận chưa khớp' : null,
              ),
              const SizedBox(height: 16),
              if (_message != null) Text(_message!, style: const TextStyle(color: Colors.green)),
              if (_error != null) Text(_error!, style: const TextStyle(color: Colors.red)),
              const SizedBox(height: 16),
              AppButton(label: 'Cập nhật mật khẩu', isLoading: _isLoading, onPressed: _submit),
            ],
          ),
        ),
      ),
    );
  }

  String _normalizeError(Object error) {
    final raw = error.toString();
    return raw.startsWith('Exception: ') ? raw.substring('Exception: '.length) : raw;
  }
}
