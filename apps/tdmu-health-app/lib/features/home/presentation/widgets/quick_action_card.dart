import 'package:flutter/material.dart';
import 'package:flutter_svg/flutter_svg.dart';

class QuickActionCard extends StatelessWidget {
  const QuickActionCard({
    super.key,
    required this.iconAsset,
    required this.title,
    required this.onTap,
    this.subtitle,
    this.accentColors = const [
      Color(0xFF2F6F8F),
      Color(0xFF4D8FB3),
      Color(0xFF78AFC8),
    ],
    this.borderColor = const Color(0x22FFFFFF),
    this.iconBackground = const Color(0x1FFFFFFF),
  });

  final String iconAsset;
  final String title;
  final String? subtitle;
  final VoidCallback onTap;
  final List<Color> accentColors;
  final Color borderColor;
  final Color iconBackground;

  static const List<Color> _defaultAccentColors = [
    Color(0xFF2F6F8F),
    Color(0xFF4D8FB3),
    Color(0xFF78AFC8),
  ];

  static const Color _defaultBorderColor = Color(0x22FFFFFF);
  static const Color _defaultIconBackground = Color(0x1FFFFFFF);

  bool get _useAutoPalette =>
      _sameColorList(accentColors, _defaultAccentColors) &&
          borderColor == _defaultBorderColor &&
          iconBackground == _defaultIconBackground;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final palette = _useAutoPalette
        ? _paletteFromIcon(iconAsset, title)
        : _ActionPalette(
      backgroundStart: accentColors.first,
      backgroundEnd:
      accentColors.length > 1 ? accentColors[1] : accentColors.first,
      borderColor: borderColor,
      iconBackground: iconBackground,
      iconBorder: borderColor.withOpacity(0.42),
      arrowBackground: Colors.white.withOpacity(0.12),
      titleColor: Colors.white,
      subtitleColor: Colors.white.withOpacity(0.82),
      decorationColor: Colors.white.withOpacity(0.05),
      shadowColor: accentColors.first.withOpacity(0.14),
    );

    return Material(
      color: Colors.transparent,
      child: InkWell(
        borderRadius: BorderRadius.circular(28),
        onTap: onTap,
        child: Ink(
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(28),
            gradient: LinearGradient(
              begin: Alignment.topLeft,
              end: Alignment.bottomRight,
              colors: [
                palette.backgroundStart,
                palette.backgroundEnd,
              ],
            ),
            border: Border.all(color: palette.borderColor),
            boxShadow: [
              BoxShadow(
                color: palette.shadowColor,
                blurRadius: 18,
                offset: const Offset(0, 10),
              ),
            ],
          ),
          child: Stack(
            children: [
              Positioned(
                top: -22,
                left: -18,
                child: _SoftBlob(
                  size: 92,
                  color: Colors.white.withOpacity(0.07),
                ),
              ),
              Positioned(
                bottom: -24,
                right: -14,
                child: _SoftBlob(
                  size: 84,
                  color: palette.decorationColor,
                ),
              ),
              Positioned(
                top: 16,
                right: 18,
                child: _DotAccent(
                  color: Colors.white.withOpacity(0.07),
                ),
              ),
              Positioned(
                top: 14,
                right: -8,
                child: Transform.rotate(
                  angle: 0.55,
                  child: Container(
                    width: 74,
                    height: 74,
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(24),
                      gradient: LinearGradient(
                        begin: Alignment.topLeft,
                        end: Alignment.bottomRight,
                        colors: [
                          Colors.white.withOpacity(0.08),
                          palette.decorationColor,
                        ],
                      ),
                      border: Border.all(
                        color: palette.borderColor.withOpacity(0.34),
                      ),
                    ),
                    child: Stack(
                      children: [
                        Positioned(
                          top: 10,
                          left: 12,
                          child: Container(
                            width: 12,
                            height: 12,
                            decoration: BoxDecoration(
                              color: Colors.white.withOpacity(0.08),
                              shape: BoxShape.circle,
                            ),
                          ),
                        ),
                        Positioned(
                          bottom: 14,
                          right: 14,
                          child: Container(
                            width: 18,
                            height: 18,
                            decoration: BoxDecoration(
                              color: Colors.white.withOpacity(0.08),
                              shape: BoxShape.circle,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
              Padding(
                padding: const EdgeInsets.all(16),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      children: [
                        Container(
                          width: 56,
                          height: 56,
                          padding: const EdgeInsets.all(12),
                          decoration: BoxDecoration(
                            color: palette.iconBackground,
                            borderRadius: BorderRadius.circular(18),
                            border: Border.all(color: palette.iconBorder),
                            boxShadow: [
                              BoxShadow(
                                color: Colors.black.withOpacity(0.05),
                                blurRadius: 10,
                                offset: const Offset(0, 2),
                              ),
                            ],
                          ),
                          child: SvgPicture.asset(
                            iconAsset,
                            fit: BoxFit.contain,
                          ),
                        ),
                        const Spacer(),
                        Container(
                          width: 38,
                          height: 38,
                          decoration: BoxDecoration(
                            color: palette.arrowBackground,
                            borderRadius: BorderRadius.circular(14),
                            border: Border.all(
                              color: palette.borderColor.withOpacity(0.75),
                            ),
                          ),
                          child: Icon(
                            Icons.arrow_outward_rounded,
                            color: palette.titleColor,
                            size: 18,
                          ),
                        ),
                      ],
                    ),
                    const Spacer(),
                    Padding(
                      padding: const EdgeInsets.only(right: 12),
                      child: Text(
                        title,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis,
                        style: theme.textTheme.titleMedium?.copyWith(
                          fontWeight: FontWeight.w800,
                          color: palette.titleColor,
                          height: 1.2,
                        ),
                      ),
                    ),
                    if (subtitle != null) ...[
                      const SizedBox(height: 8),
                      Text(
                        subtitle!,
                        maxLines: 2,
                        overflow: TextOverflow.ellipsis,
                        style: theme.textTheme.bodySmall?.copyWith(
                          color: palette.subtitleColor,
                          height: 1.4,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                    ],
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  static bool _sameColorList(List<Color> a, List<Color> b) {
    if (a.length != b.length) return false;
    for (var i = 0; i < a.length; i++) {
      if (a[i] != b[i]) return false;
    }
    return true;
  }

  static _ActionPalette _paletteFromIcon(String iconAsset, String title) {
    final key = '${iconAsset.toLowerCase()} ${title.toLowerCase()}';

    if (key.contains('chat') || key.contains('trò chuyện')) {
      return const _ActionPalette(
        backgroundStart: Color(0xFF2D8FA3),
        backgroundEnd: Color(0xFF63BCD0),
        borderColor: Color(0x2EFFFFFF),
        iconBackground: Color(0x18FFFFFF),
        iconBorder: Color(0x28FFFFFF),
        arrowBackground: Color(0x16FFFFFF),
        titleColor: Colors.white,
        subtitleColor: Color(0xDDF1FCFF),
        decorationColor: Color(0x0CFFFFFF),
        shadowColor: Color(0x22397D8A),
      );
    }

    if (key.contains('mood') ||
        key.contains('checkin') ||
        key.contains('check-in') ||
        key.contains('tâm trạng')) {
      return const _ActionPalette(
        backgroundStart: Color(0xFF9B5C77),
        backgroundEnd: Color(0xFFB06F8A),
        borderColor: Color(0x30FFFFFF),
        iconBackground: Color(0x18FFFFFF),
        iconBorder: Color(0x28FFFFFF),
        arrowBackground: Color(0x16FFFFFF),
        titleColor: Colors.white,
        subtitleColor: Color(0xEAFBF7FA),
        decorationColor: Color(0x0CFFFFFF),
        shadowColor: Color(0x226B3E52),
      );
    }

    if (key.contains('assessment') ||
        key.contains('đánh giá') ||
        key.contains('nhanh')) {
      return const _ActionPalette(
        backgroundStart: Color(0xFF4674C9),
        backgroundEnd: Color(0xFF78AEE8),
        borderColor: Color(0x2EFFFFFF),
        iconBackground: Color(0x18FFFFFF),
        iconBorder: Color(0x28FFFFFF),
        arrowBackground: Color(0x16FFFFFF),
        titleColor: Colors.white,
        subtitleColor: Color(0xDDEAF4FF),
        decorationColor: Color(0x0CFFFFFF),
        shadowColor: Color(0x223F67A6),
      );
    }

    if (key.contains('resource') || key.contains('tài nguyên')) {
      return const _ActionPalette(
        backgroundStart: Color(0xFF2F7B72),
        backgroundEnd: Color(0xFF57A196),
        borderColor: Color(0x2EFFFFFF),
        iconBackground: Color(0x18FFFFFF),
        iconBorder: Color(0x28FFFFFF),
        arrowBackground: Color(0x16FFFFFF),
        titleColor: Colors.white,
        subtitleColor: Color(0xDDF0FBF5),
        decorationColor: Color(0x0CFFFFFF),
        shadowColor: Color(0x22346E66),
      );
    }

    return const _ActionPalette(
      backgroundStart: Color(0xFF4E769C),
      backgroundEnd: Color(0xFF6C97BB),
      borderColor: Color(0x2EFFFFFF),
      iconBackground: Color(0x18FFFFFF),
      iconBorder: Color(0x28FFFFFF),
      arrowBackground: Color(0x16FFFFFF),
      titleColor: Colors.white,
      subtitleColor: Color(0xDDEFF7FF),
      decorationColor: Color(0x0CFFFFFF),
      shadowColor: Color(0x223D5E82),
    );
  }
}

class _ActionPalette {
  const _ActionPalette({
    required this.backgroundStart,
    required this.backgroundEnd,
    required this.borderColor,
    required this.iconBackground,
    required this.iconBorder,
    required this.arrowBackground,
    required this.titleColor,
    required this.subtitleColor,
    required this.decorationColor,
    required this.shadowColor,
  });

  final Color backgroundStart;
  final Color backgroundEnd;
  final Color borderColor;
  final Color iconBackground;
  final Color iconBorder;
  final Color arrowBackground;
  final Color titleColor;
  final Color subtitleColor;
  final Color decorationColor;
  final Color shadowColor;
}

class _SoftBlob extends StatelessWidget {
  const _SoftBlob({
    required this.size,
    required this.color,
  });

  final double size;
  final Color color;

  @override
  Widget build(BuildContext context) {
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        shape: BoxShape.circle,
        color: color,
        boxShadow: [
          BoxShadow(
            color: color.withOpacity(0.35),
            blurRadius: size * 0.38,
            spreadRadius: 1,
          ),
        ],
      ),
    );
  }
}

class _DotAccent extends StatelessWidget {
  const _DotAccent({
    required this.color,
  });

  final Color color;

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: 28,
      child: Wrap(
        spacing: 4,
        runSpacing: 4,
        children: List.generate(
          9,
              (_) => Container(
            width: 4,
            height: 4,
            decoration: BoxDecoration(
              color: color,
              shape: BoxShape.circle,
            ),
          ),
        ),
      ),
    );
  }
}