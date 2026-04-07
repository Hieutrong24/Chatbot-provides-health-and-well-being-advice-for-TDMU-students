import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/local_cache_service.dart';
import '../../../../core/storage/secure_storage_service.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../../../../core/widgets/confirmation_dialog.dart';
import '../../../auth_session/presentation/controllers/auth_session_controller.dart';
import '../controllers/settings_controller.dart';
import '../widgets/clear_data_tile.dart';
import '../widgets/language_tile.dart';
import '../widgets/privacy_tile.dart';

class SettingsPage extends ConsumerWidget {
  const SettingsPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final state = ref.watch(settingsControllerProvider);
    final sessionAsync = ref.watch(currentSessionProvider);
    final isAuthenticated = sessionAsync.maybeWhen(
      data: (session) => session?.isAuthenticated ?? false,
      orElse: () => false,
    );

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFF),
      appBar: AppBar(
        elevation: 0,
        backgroundColor: const Color(0xFFF4FBFF),
        surfaceTintColor: Colors.transparent,
        title: Text(
          'Cài đặt',
          style: theme.textTheme.titleLarge?.copyWith(
            fontWeight: FontWeight.w800,
            color: const Color(0xFF16324F),
          ),
        ),
      ),
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topCenter,
            end: Alignment.bottomCenter,
            colors: [
              Color(0xFFF4FBFF),
              Color(0xFFEAF7FF),
              Color(0xFFF8FDFF),
            ],
          ),
        ),
        child: ListView(
          padding: const EdgeInsets.fromLTRB(16, 8, 16, 24),
          children: [
            Container(
              padding: const EdgeInsets.all(18),
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(28),
                gradient: const LinearGradient(
                  begin: Alignment.topLeft,
                  end: Alignment.bottomRight,
                  colors: [
                    Color(0xFFE8F7FF),
                    Color(0xFFF6FCFF),
                  ],
                ),
                border: Border.all(color: const Color(0xFFDDECF7)),
                boxShadow: const [
                  BoxShadow(
                    color: Color(0x120C4A6E),
                    blurRadius: 20,
                    offset: Offset(0, 10),
                  ),
                ],
              ),
              child: Row(
                children: [
                  Container(
                    width: 56,
                    height: 56,
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(18),
                      gradient: const LinearGradient(
                        colors: [
                          Color(0xFF7CC6FE),
                          Color(0xFFBDE0FE),
                        ],
                      ),
                    ),
                    child: const Icon(
                      Icons.settings_suggest_rounded,
                      color: Color(0xFF185E8C),
                      size: 28,
                    ),
                  ),
                  const SizedBox(width: 14),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          'Tùy chỉnh ứng dụng',
                          style: theme.textTheme.titleMedium?.copyWith(
                            fontWeight: FontWeight.w800,
                            color: const Color(0xFF16324F),
                          ),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          isAuthenticated
                              ? 'Quản lý tài khoản, bảo mật và trải nghiệm sử dụng của bạn.'
                              : 'Quản lý trải nghiệm sử dụng và nâng cấp từ phiên ẩn danh khi cần.',
                          style: theme.textTheme.bodyMedium?.copyWith(
                            color: const Color(0xFF6D7E95),
                            height: 1.35,
                            fontWeight: FontWeight.w500,
                          ),
                        ),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 18),
            _SettingsSectionCard(
              child: _SettingsNavTile(
                icon: Icons.person_outline_rounded,
                title: 'Hồ sơ và tùy chọn',
                subtitle: 'Xem thông tin phiên hiện tại, truy cập bảo mật và hỗ trợ đăng nhập.',
                onTap: () => context.push(RouteNames.profilePreferences),
              ),
            ),
            const SizedBox(height: 14),
            _SettingsSectionCard(child: const PrivacyTile()),
            const SizedBox(height: 14),
            _SettingsSectionCard(
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 4),
                child: Row(
                  children: [
                    Container(
                      width: 48,
                      height: 48,
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(16),
                        gradient: const LinearGradient(
                          colors: [
                            Color(0xFF8EC5FC),
                            Color(0xFFDFF2FF),
                          ],
                        ),
                      ),
                      child: const Icon(
                        Icons.dark_mode_rounded,
                        color: Color(0xFF245C8C),
                      ),
                    ),
                    const SizedBox(width: 14),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'Giao diện tối',
                            style: theme.textTheme.titleMedium?.copyWith(
                              fontWeight: FontWeight.w800,
                              color: const Color(0xFF16324F),
                            ),
                          ),
                          const SizedBox(height: 4),
                          Text(
                            'Chuyển sang chế độ tối để dịu mắt hơn khi sử dụng ban đêm.',
                            style: theme.textTheme.bodyMedium?.copyWith(
                              color: const Color(0xFF6D7E95),
                              height: 1.35,
                              fontWeight: FontWeight.w500,
                            ),
                          ),
                        ],
                      ),
                    ),
                    const SizedBox(width: 10),
                    Switch.adaptive(
                      value: state.themeMode == ThemeMode.dark,
                      onChanged: (value) {
                        ref
                            .read(settingsControllerProvider.notifier)
                            .setThemeMode(value ? ThemeMode.dark : ThemeMode.light);
                      },
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 14),
            _SettingsSectionCard(
              child: LanguageTile(
                value: state.locale.languageCode,
                onChanged: (value) {
                  if (value == null) {
                    return;
                  }
                  ref.read(settingsControllerProvider.notifier).setLanguage(Locale(value));
                },
              ),
            ),
            const SizedBox(height: 14),
            _SettingsSectionCard(
              child: ClearDataTile(
                onTap: () => _clearLocalData(context, ref),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Future<void> _clearLocalData(BuildContext context, WidgetRef ref) async {
    final confirmed = await showConfirmationDialog(
      context,
      title: 'Xóa dữ liệu cục bộ?',
      content: 'Thao tác này sẽ xóa phiên ẩn danh, dữ liệu mood lưu trong bộ nhớ demo và token đăng nhập lưu cục bộ.',
    );

    if (confirmed != true) {
      return;
    }

    final prefs = sl<SharedPrefsService>();
    final secureStorage = sl<SecureStorageService>();
    final cache = sl<LocalCacheService>();

    await prefs.remove(StorageKeys.consentAccepted);
    await prefs.remove(StorageKeys.sessionId);
    await prefs.remove(StorageKeys.authSessionId);
    await prefs.remove(StorageKeys.authUser);
    await prefs.remove(StorageKeys.authTokenType);
    await prefs.remove(StorageKeys.authExpiresAt);
    await prefs.remove(StorageKeys.moodEntries);
    await prefs.remove(StorageKeys.languageCode);
    await prefs.remove(StorageKeys.themeMode);
    await prefs.remove('profile_preferences');

    await secureStorage.delete(key: StorageKeys.authAccessToken);
    await secureStorage.delete(key: StorageKeys.authRefreshToken);
    cache.clear();

    ref.invalidate(currentSessionProvider);
    ref.invalidate(settingsControllerProvider);

    if (!context.mounted) {
      return;
    }

    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(content: Text('Đã xóa dữ liệu cục bộ của ứng dụng.')),
    );
  }
}

class _SettingsSectionCard extends StatelessWidget {
  const _SettingsSectionCard({required this.child});

  final Widget child;

  @override
  Widget build(BuildContext context) {
    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(26),
        gradient: const LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [
            Colors.white,
            Color(0xFFF8FCFF),
          ],
        ),
        border: Border.all(color: const Color(0xFFE2EEF7)),
        boxShadow: const [
          BoxShadow(
            color: Color(0x100C4A6E),
            blurRadius: 18,
            offset: Offset(0, 8),
          ),
        ],
      ),
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
        child: child,
      ),
    );
  }
}

class _SettingsNavTile extends StatelessWidget {
  const _SettingsNavTile({
    required this.icon,
    required this.title,
    required this.subtitle,
    required this.onTap,
  });

  final IconData icon;
  final String title;
  final String subtitle;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return ListTile(
      contentPadding: const EdgeInsets.symmetric(horizontal: 4, vertical: 4),
      leading: Container(
        width: 48,
        height: 48,
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(16),
          gradient: const LinearGradient(
            colors: [
              Color(0xFF8EC5FC),
              Color(0xFFDFF2FF),
            ],
          ),
        ),
        child: Icon(icon, color: const Color(0xFF245C8C)),
      ),
      title: Text(
        title,
        style: theme.textTheme.titleMedium?.copyWith(
          fontWeight: FontWeight.w800,
          color: const Color(0xFF16324F),
        ),
      ),
      subtitle: Text(
        subtitle,
        style: theme.textTheme.bodyMedium?.copyWith(
          color: const Color(0xFF6D7E95),
          height: 1.35,
          fontWeight: FontWeight.w500,
        ),
      ),
      trailing: const Icon(Icons.chevron_right_rounded, color: Color(0xFF2A6F97)),
      onTap: onTap,
    );
  }
}
