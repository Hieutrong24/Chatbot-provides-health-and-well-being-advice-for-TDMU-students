import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../auth_session/presentation/controllers/auth_session_controller.dart';
import '../../../settings/presentation/controllers/settings_controller.dart';
import '../controllers/profile_preferences_controller.dart';

class ProfilePreferencesPage extends ConsumerWidget {
  const ProfilePreferencesPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final sessionAsync = ref.watch(currentSessionProvider);
    final settings = ref.watch(settingsControllerProvider);
    final preferencesAsync = ref.watch(profilePreferencesControllerProvider);

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFF),
      appBar: AppBar(
        backgroundColor: const Color(0xFFF4FBFF),
        elevation: 0,
        surfaceTintColor: Colors.transparent,
        title: const Text('Hồ sơ và tùy chọn'),
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 24),
        children: [
          sessionAsync.when(
            data: (session) => _OverviewCard(
              name: session?.isAuthenticated == true
                  ? (session?.fullName?.trim().isNotEmpty == true ? session!.fullName!.trim() : 'Người dùng đã đăng nhập')
                  : 'Phiên ẩn danh',
              subtitle: session?.isAuthenticated == true
                  ? (session?.email ?? 'Chưa có email')
                  : 'Bạn đang sử dụng ứng dụng ở chế độ ẩn danh.',
              sessionId: session?.sessionId ?? 'Chưa có',
              languageLabel: settings.locale.languageCode == 'vi' ? 'Tiếng Việt' : 'English',
              themeLabel: settings.themeMode == ThemeMode.dark ? 'Tối' : 'Sáng',
            ),
            loading: () => const Center(child: Padding(
              padding: EdgeInsets.all(24),
              child: CircularProgressIndicator(),
            )),
            error: (error, _) => Text('$error'),
          ),
          const SizedBox(height: 16),
          preferencesAsync.when(
            data: (preferences) => _PreferenceCard(
              tone: preferences.supportTone,
              quickCheckinEnabled: preferences.quickCheckinEnabled,
              showEmergencyShortcuts: preferences.showEmergencyShortcuts,
              onToneChanged: (value) => ref.read(profilePreferencesControllerProvider.notifier).update(supportTone: value),
              onQuickCheckinChanged: (value) => ref.read(profilePreferencesControllerProvider.notifier).update(quickCheckinEnabled: value),
              onEmergencyChanged: (value) => ref.read(profilePreferencesControllerProvider.notifier).update(showEmergencyShortcuts: value),
            ),
            loading: () => const Center(child: Padding(
              padding: EdgeInsets.all(24),
              child: CircularProgressIndicator(),
            )),
            error: (error, _) => Text('$error'),
          ),
          const SizedBox(height: 16),
          _ActionCard(
            title: 'Tài khoản và bảo mật',
            actions: [
              _ActionItem(label: 'Xác minh email', onTap: () => context.push(RouteNames.verifyEmail)),
              _ActionItem(label: 'Đổi mật khẩu', onTap: () => context.push(RouteNames.changePassword)),
              _ActionItem(label: 'Quản lý phiên đăng nhập', onTap: () => context.push(RouteNames.accountSessions)),
              _ActionItem(label: 'Quên mật khẩu', onTap: () => context.push(RouteNames.forgotPassword)),
              _ActionItem(label: 'Đặt lại mật khẩu bằng token', onTap: () => context.push(RouteNames.resetPassword)),
            ],
          ),
        ],
      ),
    );
  }
}

class _OverviewCard extends StatelessWidget {
  const _OverviewCard({
    required this.name,
    required this.subtitle,
    required this.sessionId,
    required this.languageLabel,
    required this.themeLabel,
  });

  final String name;
  final String subtitle;
  final String sessionId;
  final String languageLabel;
  final String themeLabel;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(28),
        gradient: const LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [Color(0xFFE8F7FF), Color(0xFFF6FCFF)],
        ),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(name, style: Theme.of(context).textTheme.titleLarge?.copyWith(fontWeight: FontWeight.w800)),
          const SizedBox(height: 6),
          Text(subtitle),
          const SizedBox(height: 12),
          Text('Mã phiên: $sessionId'),
          Text('Ngôn ngữ: $languageLabel'),
          Text('Giao diện: $themeLabel'),
        ],
      ),
    );
  }
}

class _PreferenceCard extends StatelessWidget {
  const _PreferenceCard({
    required this.tone,
    required this.quickCheckinEnabled,
    required this.showEmergencyShortcuts,
    required this.onToneChanged,
    required this.onQuickCheckinChanged,
    required this.onEmergencyChanged,
  });

  final String tone;
  final bool quickCheckinEnabled;
  final bool showEmergencyShortcuts;
  final ValueChanged<String> onToneChanged;
  final ValueChanged<bool> onQuickCheckinChanged;
  final ValueChanged<bool> onEmergencyChanged;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(24),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text('Tùy chọn hỗ trợ cá nhân', style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.w800)),
          const SizedBox(height: 12),
          Wrap(
            spacing: 8,
            children: [
              ChoiceChip(
                label: const Text('Nhẹ nhàng'),
                selected: tone == 'gentle',
                onSelected: (_) => onToneChanged('gentle'),
              ),
              ChoiceChip(
                label: const Text('Trực tiếp'),
                selected: tone == 'direct',
                onSelected: (_) => onToneChanged('direct'),
              ),
            ],
          ),
          const SizedBox(height: 12),
          SwitchListTile.adaptive(
            contentPadding: EdgeInsets.zero,
            title: const Text('Ưu tiên check-in nhanh'),
            value: quickCheckinEnabled,
            onChanged: onQuickCheckinChanged,
          ),
          SwitchListTile.adaptive(
            contentPadding: EdgeInsets.zero,
            title: const Text('Hiển thị lối tắt hỗ trợ khẩn cấp'),
            value: showEmergencyShortcuts,
            onChanged: onEmergencyChanged,
          ),
        ],
      ),
    );
  }
}

class _ActionCard extends StatelessWidget {
  const _ActionCard({required this.title, required this.actions});

  final String title;
  final List<_ActionItem> actions;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(24)),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: Theme.of(context).textTheme.titleMedium?.copyWith(fontWeight: FontWeight.w800)),
          const SizedBox(height: 8),
          ...actions.map(
            (item) => ListTile(
              contentPadding: EdgeInsets.zero,
              title: Text(item.label),
              trailing: const Icon(Icons.chevron_right_rounded),
              onTap: item.onTap,
            ),
          ),
        ],
      ),
    );
  }
}

class _ActionItem {
  const _ActionItem({required this.label, required this.onTap});

  final String label;
  final VoidCallback onTap;
}
