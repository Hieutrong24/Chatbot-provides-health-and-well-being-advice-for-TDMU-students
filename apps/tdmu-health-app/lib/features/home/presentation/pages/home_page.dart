import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_svg/flutter_svg.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../auth_session/presentation/controllers/auth_session_controller.dart';
import '../controllers/home_controller.dart';
import '../widgets/emergency_banner.dart';
import '../widgets/quick_action_card.dart';
import '../widgets/wellbeing_summary_card.dart';

class HomePage extends ConsumerWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final dashboardAsync = ref.watch(homeDashboardProvider);
    final sessionAsync = ref.watch(currentSessionProvider);

    final isAnonymous = sessionAsync.maybeWhen(
      data: (session) => session?.isAnonymous ?? true,
      orElse: () => true,
    );

    final summary = dashboardAsync.maybeWhen(
      data: (dashboard) => dashboard.summary,
      orElse: () => 'Đang tổng hợp wellbeing insight cho bạn...',
    );

    final recommendations = dashboardAsync.maybeWhen(
      data: (dashboard) => dashboard.recommendations,
      orElse: () => const <String>[],
    );

    final riskLevel = dashboardAsync.maybeWhen(
      data: (dashboard) => dashboard.riskLevel,
      orElse: () => 'none',
    );

    return Scaffold(
      backgroundColor: const Color(0xFFF3FBF7),
      appBar: AppBar(
        backgroundColor: const Color(0xFFF3FBF7),
        surfaceTintColor: Colors.transparent,
        elevation: 0,
        toolbarHeight: 74,
        titleSpacing: 16,
        title: Row(
          children: [
            Container(
              width: 46,
              height: 46,
              padding: const EdgeInsets.all(8),
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: const Color(0xFFD7F1E4)),
                boxShadow: const [
                  BoxShadow(
                    color: Color(0x140B8F5A),
                    blurRadius: 18,
                    offset: Offset(0, 8),
                  ),
                ],
              ),
              child: SvgPicture.asset(
                'assets/images/hb_logo_green.svg',
                fit: BoxFit.contain,
              ),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Text(
                    'HB Health',
                    style: theme.textTheme.titleLarge?.copyWith(
                      fontWeight: FontWeight.w900,
                      color: const Color(0xFF175B43),
                      height: 1.1,
                    ),
                  ),
                  const SizedBox(height: 2),
                  Text(
                    'Nhẹ nhàng • Bình an • Tích cực',
                    style: theme.textTheme.bodySmall?.copyWith(
                      color: const Color(0xFF5E8F7A),
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
        actions: [
          Padding(
            padding: const EdgeInsets.only(right: 16),
            child: Container(
              decoration: BoxDecoration(
                color: Colors.white,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: const Color(0xFFD7F1E4)),
              ),
              child: IconButton(
                onPressed: () => context.go(RouteNames.settings),
                icon: const Icon(
                  Icons.settings_outlined,
                  color: Color(0xFF256F56),
                ),
              ),
            ),
          ),
        ],
      ),
      body: ListView(
        padding: const EdgeInsets.fromLTRB(16, 6, 16, 28),
        children: [
          _HeroHeader(
            isAnonymous: isAnonymous,
            riskLevel: riskLevel,
            recommendationCount: recommendations.length,
          ),
          const SizedBox(height: 14),
          if (riskLevel == 'high' || riskLevel == 'critical')
            Padding(
              padding: const EdgeInsets.only(bottom: 14),
              child: EmergencyBanner(
                onTap: () => context.push(RouteNames.emergency),
              ),
            ),
          WellbeingSummaryCard(summary: summary),
          if (isAnonymous) ...[
            const SizedBox(height: 14),
            _AnonymousModeCard(
              onLogin: () => context.push(RouteNames.login),
              onRegister: () => context.push(RouteNames.register),
            ),
          ],
          const SizedBox(height: 18),
          _SectionHeader(
            title: 'Tính năng nhanh',
            subtitle: 'Chọn nội dung bạn muốn sử dụng ngay',
          ),
          const SizedBox(height: 12),
          GridView.count(
            crossAxisCount: 2,
            childAspectRatio: 1.06,
            mainAxisSpacing: 12,
            crossAxisSpacing: 12,
            shrinkWrap: true,
            physics: const NeverScrollableScrollPhysics(),
            children: [
              QuickActionCard(
                iconAsset: 'assets/icons/icon_chat_ai.svg',
                title: 'Trò chuyện',
                onTap: () => context.go(RouteNames.chat),
              ),
              QuickActionCard(
                iconAsset: 'assets/icons/icon_mood_checkin.svg',
                title: 'Check-in tâm trạng',
                onTap: () => context.go(RouteNames.mood),
              ),
              QuickActionCard(
                iconAsset: 'assets/icons/icon_quick_assessment.svg',
                title: 'Đánh giá nhanh',
                onTap: () => context.push(RouteNames.wellbeing),
              ),
              QuickActionCard(
                iconAsset: 'assets/icons/icon_resources.svg',
                title: 'Tài nguyên',
                onTap: () => context.go(RouteNames.resources),
              ),
            ],
          ),
          if (recommendations.isNotEmpty) ...[
            const SizedBox(height: 18),
            _SectionHeader(
              title: 'Khuyến nghị hôm nay',
              subtitle: 'Một vài gợi ý dịu nhẹ để chăm sóc bản thân',
            ),
            const SizedBox(height: 12),
            _RecommendationCard(recommendations: recommendations),
          ],
        ],
      ),
    );
  }
}

class _HeroHeader extends StatelessWidget {
  const _HeroHeader({
    required this.isAnonymous,
    required this.riskLevel,
    required this.recommendationCount,
  });

  final bool isAnonymous;
  final String riskLevel;
  final int recommendationCount;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(30),
        gradient: const LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [
            Color(0xFFE7FFF5),
            Color(0xFFD8F7E8),
            Color(0xFFCDEFDFFF),
          ],
        ),
        border: Border.all(color: const Color(0xFFCEEFDF)),
        boxShadow: const [
          BoxShadow(
            color: Color(0x120D8A58),
            blurRadius: 24,
            offset: Offset(0, 12),
          ),
        ],
      ),
      child: Stack(
        children: [
          Positioned(
            top: -28,
            right: -18,
            child: Container(
              width: 110,
              height: 110,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: Colors.white.withOpacity(0.45),
              ),
            ),
          ),
          Positioned(
            bottom: -30,
            left: -12,
            child: Container(
              width: 90,
              height: 90,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: const Color(0x80FFFFFF),
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(18),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  children: [
                    Container(
                      width: 54,
                      height: 54,
                      padding: const EdgeInsets.all(10),
                      decoration: BoxDecoration(
                        color: Colors.white.withOpacity(0.9),
                        borderRadius: BorderRadius.circular(18),
                        border: Border.all(color: const Color(0xFFD7F1E4)),
                      ),
                      child: SvgPicture.asset(
                        'assets/images/hb_logo_green.svg',
                        fit: BoxFit.contain,
                      ),
                    ),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Text(
                        'Không gian chăm sóc sức khỏe nhẹ nhàng cho bạn',
                        style: theme.textTheme.titleMedium?.copyWith(
                          fontWeight: FontWeight.w900,
                          color: const Color(0xFF175B43),
                          height: 1.25,
                        ),
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: 12),
                Text(
                  'Theo dõi cảm xúc, trò chuyện an toàn và nhận gợi ý phù hợp theo trạng thái hiện tại.',
                  style: theme.textTheme.bodyMedium?.copyWith(
                    color: const Color(0xFF517B69),
                    height: 1.45,
                    fontWeight: FontWeight.w600,
                  ),
                ),
                const SizedBox(height: 16),
                Wrap(
                  spacing: 10,
                  runSpacing: 10,
                  children: [
                    _InfoChip(
                      icon: isAnonymous
                          ? Icons.visibility_off_outlined
                          : Icons.verified_user_outlined,
                      label: isAnonymous ? 'Chế độ ẩn danh' : 'Phiên đã xác thực',
                      background: const Color(0xFFFFFFFF),
                      foreground: const Color(0xFF21684E),
                    ),
                    _InfoChip(
                      icon: _riskIcon(riskLevel),
                      label: _riskLabel(riskLevel),
                      background: _riskBackground(riskLevel),
                      foreground: _riskForeground(riskLevel),
                    ),
                    _InfoChip(
                      icon: Icons.tips_and_updates_outlined,
                      label: '$recommendationCount gợi ý',
                      background: const Color(0xFFFFFFFF),
                      foreground: const Color(0xFF21684E),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class _AnonymousModeCard extends StatelessWidget {
  const _AnonymousModeCard({
    required this.onLogin,
    required this.onRegister,
  });

  final VoidCallback onLogin;
  final VoidCallback onRegister;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: Colors.white,
        borderRadius: BorderRadius.circular(26),
        border: Border.all(color: const Color(0xFFD9EEE4)),
        boxShadow: const [
          BoxShadow(
            color: Color(0x100F8A59),
            blurRadius: 22,
            offset: Offset(0, 10),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                width: 46,
                height: 46,
                decoration: BoxDecoration(
                  color: const Color(0xFFE9FAF2),
                  borderRadius: BorderRadius.circular(16),
                ),
                child: const Icon(
                  Icons.shield_moon_outlined,
                  color: Color(0xFF247356),
                ),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Text(
                  'Bạn đang dùng ở chế độ ẩn danh',
                  style: theme.textTheme.titleMedium?.copyWith(
                    fontWeight: FontWeight.w900,
                    color: const Color(0xFF174F3C),
                  ),
                ),
              ),
            ],
          ),
          const SizedBox(height: 12),
          Text(
            'Bạn vẫn có thể trò chuyện và theo dõi cảm xúc. Đăng nhập khi muốn quản lý bảo mật và phiên truy cập tài khoản.',
            style: theme.textTheme.bodyMedium?.copyWith(
              color: const Color(0xFF5D7E70),
              height: 1.45,
              fontWeight: FontWeight.w600,
            ),
          ),
          const SizedBox(height: 14),
          Row(
            children: [
              Expanded(
                child: FilledButton.icon(
                  onPressed: onLogin,
                  style: FilledButton.styleFrom(
                    backgroundColor: const Color(0xFF2E8B68),
                    foregroundColor: Colors.white,
                    padding: const EdgeInsets.symmetric(
                      horizontal: 16,
                      vertical: 14,
                    ),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(16),
                    ),
                  ),
                  icon: const Icon(Icons.login_rounded),
                  label: const Text('Đăng nhập'),
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: OutlinedButton.icon(
                  onPressed: onRegister,
                  style: OutlinedButton.styleFrom(
                    foregroundColor: const Color(0xFF2E8B68),
                    side: const BorderSide(color: Color(0xFFBEE4D1)),
                    padding: const EdgeInsets.symmetric(
                      horizontal: 16,
                      vertical: 14,
                    ),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(16),
                    ),
                  ),
                  icon: const Icon(Icons.person_add_alt_1_rounded),
                  label: const Text('Tạo tài khoản'),
                ),
              ),
            ],
          ),
        ],
      ),
    );
  }
}

class _RecommendationCard extends StatelessWidget {
  const _RecommendationCard({required this.recommendations});

  final List<String> recommendations;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(26),
        gradient: const LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [
            Color(0xFFFFFFFF),
            Color(0xFFF4FFF9),
          ],
        ),
        border: Border.all(color: const Color(0xFFD9EEE4)),
        boxShadow: const [
          BoxShadow(
            color: Color(0x100F8A59),
            blurRadius: 22,
            offset: Offset(0, 10),
          ),
        ],
      ),
      child: Column(
        children: recommendations
            .map(
              (item) => Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Container(
                  width: 28,
                  height: 28,
                  decoration: BoxDecoration(
                    color: const Color(0xFFEAF8F1),
                    borderRadius: BorderRadius.circular(10),
                  ),
                  child: const Icon(
                    Icons.check_rounded,
                    size: 18,
                    color: Color(0xFF2E8B68),
                  ),
                ),
                const SizedBox(width: 10),
                Expanded(
                  child: Padding(
                    padding: const EdgeInsets.only(top: 2),
                    child: Text(
                      item,
                      style: theme.textTheme.bodyMedium?.copyWith(
                        color: const Color(0xFF496D60),
                        height: 1.45,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ),
        )
            .toList(),
      ),
    );
  }
}

class _SectionHeader extends StatelessWidget {
  const _SectionHeader({
    required this.title,
    required this.subtitle,
  });

  final String title;
  final String subtitle;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 2),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(
            title,
            style: theme.textTheme.titleLarge?.copyWith(
              fontWeight: FontWeight.w900,
              color: const Color(0xFF184F3D),
            ),
          ),
          const SizedBox(height: 4),
          Text(
            subtitle,
            style: theme.textTheme.bodySmall?.copyWith(
              color: const Color(0xFF6C8E80),
              fontWeight: FontWeight.w600,
            ),
          ),
        ],
      ),
    );
  }
}

class _InfoChip extends StatelessWidget {
  const _InfoChip({
    required this.icon,
    required this.label,
    required this.background,
    required this.foreground,
  });

  final IconData icon;
  final String label;
  final Color background;
  final Color foreground;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      decoration: BoxDecoration(
        color: background,
        borderRadius: BorderRadius.circular(999),
        border: Border.all(color: Colors.white.withOpacity(0.7)),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(icon, size: 18, color: foreground),
          const SizedBox(width: 8),
          Text(
            label,
            style: TextStyle(
              color: foreground,
              fontWeight: FontWeight.w800,
              fontSize: 12.5,
            ),
          ),
        ],
      ),
    );
  }
}

String _riskLabel(String riskLevel) {
  switch (riskLevel) {
    case 'critical':
      return 'Nguy cơ rất cao';
    case 'high':
      return 'Cần ưu tiên hỗ trợ';
    case 'medium':
      return 'Theo dõi thêm';
    case 'low':
      return 'Ổn định';
    default:
      return 'An toàn';
  }
}

IconData _riskIcon(String riskLevel) {
  switch (riskLevel) {
    case 'critical':
      return Icons.warning_amber_rounded;
    case 'high':
      return Icons.priority_high_rounded;
    case 'medium':
      return Icons.health_and_safety_outlined;
    case 'low':
      return Icons.favorite_border_rounded;
    default:
      return Icons.spa_outlined;
  }
}

Color _riskBackground(String riskLevel) {
  switch (riskLevel) {
    case 'critical':
      return const Color(0xFFFFEEE9);
    case 'high':
      return const Color(0xFFFFF4E8);
    case 'medium':
      return const Color(0xFFF6F6E8);
    case 'low':
      return const Color(0xFFEAF8F1);
    default:
      return const Color(0xFFFFFFFF);
  }
}

Color _riskForeground(String riskLevel) {
  switch (riskLevel) {
    case 'critical':
      return const Color(0xFFD54F3F);
    case 'high':
      return const Color(0xFFC97A1B);
    case 'medium':
      return const Color(0xFF8C8A2B);
    case 'low':
      return const Color(0xFF2E8B68);
    default:
      return const Color(0xFF21684E);
  }
}