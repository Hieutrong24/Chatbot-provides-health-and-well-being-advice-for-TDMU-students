import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../../../core/widgets/confirmation_dialog.dart';
import '../../domain/entities/auth_device_session_entity.dart';
import '../../domain/usecases/get_account_sessions.dart';
import '../../domain/usecases/revoke_account_session.dart';
import '../../domain/usecases/revoke_other_sessions.dart';
import '../controllers/auth_session_controller.dart';

final accountSessionsProvider = FutureProvider.autoDispose<List<AuthDeviceSessionEntity>>((ref) async {
  return sl<GetAccountSessions>()();
});

class AccountSessionsPage extends ConsumerWidget {
  const AccountSessionsPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final sessionAsync = ref.watch(currentSessionProvider);
    final sessionsAsync = ref.watch(accountSessionsProvider);

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFF),
      appBar: AppBar(
        backgroundColor: const Color(0xFFF4FBFF),
        elevation: 0,
        surfaceTintColor: Colors.transparent,
        title: const Text('Quản lý phiên đăng nhập'),
        actions: [
          IconButton(
            onPressed: () => ref.invalidate(accountSessionsProvider),
            icon: const Icon(Icons.refresh_rounded),
          ),
        ],
      ),
      body: sessionAsync.when(
        data: (currentSession) {
          if (currentSession == null || !currentSession.isAuthenticated) {
            return const Center(
              child: Padding(
                padding: EdgeInsets.all(24),
                child: Text('Bạn cần đăng nhập để xem và quản lý các phiên truy cập tài khoản.'),
              ),
            );
          }

          return sessionsAsync.when(
            data: (items) => ListView(
              padding: const EdgeInsets.fromLTRB(16, 8, 16, 24),
              children: [
                Card(
                  child: ListTile(
                    leading: const Icon(Icons.devices_rounded),
                    title: const Text('Phiên đăng nhập đang ghi nhận'),
                    subtitle: Text('${items.length} phiên đang được hệ thống quản lý cho tài khoản của bạn.'),
                    trailing: OutlinedButton(
                      onPressed: items.isEmpty ? null : () => _revokeAll(context, ref),
                      child: const Text('Thu hồi phiên khác'),
                    ),
                  ),
                ),
                const SizedBox(height: 12),
                if (items.isEmpty)
                  const Center(child: Padding(
                    padding: EdgeInsets.all(32),
                    child: Text('Chưa có phiên đăng nhập nào để hiển thị.'),
                  ))
                else
                  ...items.map(
                    (item) => Card(
                      child: ListTile(
                        leading: Icon(item.isCurrent ? Icons.smartphone_rounded : Icons.devices_other_rounded),
                        title: Text(item.deviceLabel?.trim().isNotEmpty == true ? item.deviceLabel! : 'Thiết bị chưa đặt tên'),
                        subtitle: Text(
                          'Bắt đầu: ${item.issuedAt.toLocal()}\nHết hạn: ${item.expiresAt.toLocal()}${item.isCurrent ? '\nPhiên hiện tại' : ''}',
                        ),
                        isThreeLine: true,
                        trailing: item.isCurrent
                            ? const Chip(label: Text('Hiện tại'))
                            : IconButton(
                                onPressed: () => _revokeOne(context, ref, item.id),
                                icon: const Icon(Icons.logout_rounded),
                              ),
                      ),
                    ),
                  ),
              ],
            ),
            loading: () => const Center(child: CircularProgressIndicator()),
            error: (error, _) => Center(child: Padding(
              padding: const EdgeInsets.all(24),
              child: Text('$error', textAlign: TextAlign.center),
            )),
          );
        },
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (error, _) => Center(child: Text('$error')),
      ),
    );
  }

  Future<void> _revokeOne(BuildContext context, WidgetRef ref, String sessionId) async {
    final confirmed = await showConfirmationDialog(
      context,
      title: 'Thu hồi phiên này?',
      content: 'Phiên thiết bị đã chọn sẽ bị vô hiệu hóa và cần đăng nhập lại nếu muốn tiếp tục sử dụng.',
    );

    if (confirmed != true || !context.mounted) {
      return;
    }

    try {
      await sl<RevokeAccountSession>()(sessionId);
      ref.invalidate(accountSessionsProvider);
      if (context.mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('Đã thu hồi phiên đã chọn.')),
        );
      }
    } catch (error) {
      if (context.mounted) {
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(_normalizeError(error))));
      }
    }
  }

  Future<void> _revokeAll(BuildContext context, WidgetRef ref) async {
    final confirmed = await showConfirmationDialog(
      context,
      title: 'Thu hồi tất cả phiên khác?',
      content: 'Những phiên đăng nhập trên thiết bị khác sẽ bị đăng xuất.',
    );

    if (confirmed != true || !context.mounted) {
      return;
    }

    try {
      await sl<RevokeOtherSessions>()();
      ref.invalidate(accountSessionsProvider);
      if (context.mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('Đã thu hồi các phiên đăng nhập khác.')),
        );
      }
    } catch (error) {
      if (context.mounted) {
        ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(_normalizeError(error))));
      }
    }
  }

  String _normalizeError(Object error) {
    final raw = error.toString();
    if (raw.startsWith('Exception: ')) {
      return raw.substring('Exception: '.length);
    }
    return raw;
  }
}
