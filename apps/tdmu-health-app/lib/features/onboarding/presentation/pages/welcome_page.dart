import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/localization/app_localizations.dart';
import '../../../../app/router/route_names.dart';
import '../../../../app/theme/app_colors.dart';
import '../../../../core/widgets/app_button.dart';
import '../../../../core/widgets/section_card.dart';

class WelcomePage extends StatelessWidget {
  const WelcomePage({super.key});

  @override
  Widget build(BuildContext context) {
    final l10n = AppLocalizations.of(context);

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFB),
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Spacer(),
              Container(
                height: 290,
                width: double.infinity,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(36),
                  gradient: LinearGradient(
                    colors: [
                      const Color(0xFFDDF6F4),
                      AppColors.secondary.withOpacity(0.88),
                      AppColors.primary.withOpacity(0.92),
                    ],
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                  ),
                  boxShadow: [
                    BoxShadow(
                      color: AppColors.primary.withOpacity(0.18),
                      blurRadius: 28,
                      offset: const Offset(0, 14),
                    ),
                  ],
                ),
                child: Stack(
                  children: [
                    Positioned(
                      top: 28,
                      left: 26,
                      child: _decorCircle(
                        icon: Icons.favorite_rounded,
                        bgColor: Colors.white.withOpacity(0.22),
                        iconColor: const Color(0xFFFF7DA8),
                      ),
                    ),
                    Positioned(
                      top: 34,
                      right: 28,
                      child: _decorCircle(
                        icon: Icons.wb_sunny_rounded,
                        bgColor: Colors.white.withOpacity(0.20),
                        iconColor: const Color(0xFFFFC857),
                      ),
                    ),
                    Positioned(
                      bottom: 42,
                      left: 34,
                      child: _decorCircle(
                        icon: Icons.spa_rounded,
                        bgColor: Colors.white.withOpacity(0.18),
                        iconColor: const Color(0xFF7ED6A7),
                      ),
                    ),
                    Positioned(
                      bottom: 26,
                      right: 32,
                      child: _decorCircle(
                        icon: Icons.auto_awesome_rounded,
                        bgColor: Colors.white.withOpacity(0.18),
                        iconColor: const Color(0xFFB69CFF),
                      ),
                    ),
                    Center(
                      child: Container(
                        height: 132,
                        width: 132,
                        decoration: BoxDecoration(
                          shape: BoxShape.circle,
                          color: Colors.white.withOpacity(0.18),
                          border: Border.all(
                            color: Colors.white.withOpacity(0.28),
                            width: 1.2,
                          ),
                        ),
                        child: const Icon(
                          Icons.self_improvement_rounded,
                          size: 76,
                          color: Colors.white,
                        ),
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 28),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
                decoration: BoxDecoration(
                  color: const Color(0xFFE4F7F3),
                  borderRadius: BorderRadius.circular(999),
                ),
                child: const Text(
                  'Chào mừng bạn đến với không gian hỗ trợ an toàn',
                  style: TextStyle(
                    fontSize: 12.5,
                    fontWeight: FontWeight.w600,
                    color: Color(0xFF218A7A),
                  ),
                ),
              ),
              const SizedBox(height: 16),
              Text(
                l10n.text('welcomeTitle'),
                style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                  fontWeight: FontWeight.w800,
                  height: 1.2,
                  color: const Color(0xFF163C3A),
                ),
              ),
              const SizedBox(height: 12),
              SectionCard(
                child: Text(
                  l10n.text('welcomeBody'),
                  style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                    height: 1.55,
                    color: const Color(0xFF4A6663),
                  ),
                ),
              ),
              const SizedBox(height: 18),
              Container(
                padding: const EdgeInsets.all(14),
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.circular(22),
                  border: Border.all(color: const Color(0xFFD8EEEB)),
                ),
                child: const Row(
                  children: [
                    _MiniInfoChip(
                      icon: Icons.lock_rounded,
                      label: 'Riêng tư',
                      iconColor: Color(0xFF4DAA9A),
                    ),
                    SizedBox(width: 10),
                    _MiniInfoChip(
                      icon: Icons.health_and_safety_rounded,
                      label: 'An toàn',
                      iconColor: Color(0xFF5BA9F8),
                    ),
                    SizedBox(width: 10),
                    _MiniInfoChip(
                      icon: Icons.favorite_rounded,
                      label: 'Thân thiện',
                      iconColor: Color(0xFFFF7DA8),
                    ),
                  ],
                ),
              ),
              const Spacer(),
              AppButton(
                label: l10n.text('continue'),
                onPressed: () => context.push(RouteNames.privacy),
              ),
            ],
          ),
        ),
      ),
    );
  }

  static Widget _decorCircle({
    required IconData icon,
    required Color bgColor,
    required Color iconColor,
  }) {
    return Container(
      height: 46,
      width: 46,
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        color: bgColor,
      ),
      child: Icon(icon, color: iconColor, size: 24),
    );
  }
}

class _MiniInfoChip extends StatelessWidget {
  const _MiniInfoChip({
    required this.icon,
    required this.label,
    required this.iconColor,
  });

  final IconData icon;
  final String label;
  final Color iconColor;

  @override
  Widget build(BuildContext context) {
    return Expanded(
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 12),
        decoration: BoxDecoration(
          color: const Color(0xFFF7FCFC),
          borderRadius: BorderRadius.circular(16),
        ),
        child: Row(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            Icon(icon, size: 18, color: iconColor),
            const SizedBox(width: 6),
            Flexible(
              child: Text(
                label,
                overflow: TextOverflow.ellipsis,
                style: const TextStyle(
                  fontSize: 12.5,
                  fontWeight: FontWeight.w700,
                  color: Color(0xFF355755),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}


