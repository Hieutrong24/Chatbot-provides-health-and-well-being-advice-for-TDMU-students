import 'package:flutter/material.dart';

class MoodSelector extends StatelessWidget {
  const MoodSelector({
    super.key,
    required this.selected,
    required this.onSelected,
  });

  final String selected;
  final ValueChanged<String> onSelected;

  static const moods = ['Rất tốt', 'Ổn', 'Căng thẳng', 'Mệt mỏi', 'Buồn'];

  String _emoji(String mood) {
    switch (mood) {
      case 'Rất tốt':
        return '😄';
      case 'Ổn':
        return '🙂';
      case 'Căng thẳng':
        return '😵';
      case 'Mệt mỏi':
        return '😴';
      case 'Buồn':
        return '😔';
      default:
        return '🙂';
    }
  }

  IconData _icon(String mood) {
    switch (mood) {
      case 'Rất tốt':
        return Icons.wb_sunny_rounded;
      case 'Ổn':
        return Icons.favorite_rounded;
      case 'Căng thẳng':
        return Icons.psychology_alt_rounded;
      case 'Mệt mỏi':
        return Icons.nightlight_round;
      case 'Buồn':
        return Icons.cloud_rounded;
      default:
        return Icons.mood_rounded;
    }
  }

  List<Color> _colors(String mood) {
    switch (mood) {
      case 'Rất tốt':
        return const [Color(0xFF98E2D6), Color(0xFFD5F7F1)];
      case 'Ổn':
        return const [Color(0xFF8EC5FC), Color(0xFFDFF2FF)];
      case 'Căng thẳng':
        return const [Color(0xFFFFC58F), Color(0xFFFFEACC)];
      case 'Mệt mỏi':
        return const [Color(0xFFC8B6FF), Color(0xFFECE4FF)];
      case 'Buồn':
        return const [Color(0xFFFFB3C7), Color(0xFFFFE3EC)];
      default:
        return const [Color(0xFFBDE0FE), Color(0xFFEAF7FF)];
    }
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);

    return LayoutBuilder(
      builder: (context, constraints) {
        const spacing = 12.0;
        final crossAxisCount = constraints.maxWidth >= 520 ? 3 : 2;
        final itemWidth =
            (constraints.maxWidth - spacing * (crossAxisCount - 1)) / crossAxisCount;

        return Wrap(
          spacing: spacing,
          runSpacing: spacing,
          children: moods.map((mood) {
            final isSelected = mood == selected;
            final colors = _colors(mood);

            return SizedBox(
              width: itemWidth,
              child: Material(
                color: Colors.transparent,
                child: InkWell(
                  borderRadius: BorderRadius.circular(24),
                  onTap: () => onSelected(mood),
                  child: AnimatedContainer(
                    duration: const Duration(milliseconds: 220),
                    curve: Curves.easeOut,
                    height: 136,
                    padding: const EdgeInsets.all(14),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(24),
                      gradient: isSelected
                          ? LinearGradient(
                        begin: Alignment.topLeft,
                        end: Alignment.bottomRight,
                        colors: colors,
                      )
                          : const LinearGradient(
                        begin: Alignment.topLeft,
                        end: Alignment.bottomRight,
                        colors: [
                          Colors.white,
                          Color(0xFFF8FCFF),
                        ],
                      ),
                      border: Border.all(
                        color: isSelected ? colors.first : const Color(0xFFE1EDF7),
                        width: isSelected ? 1.6 : 1,
                      ),
                      boxShadow: [
                        BoxShadow(
                          color: isSelected
                              ? colors.first.withOpacity(0.24)
                              : const Color(0x100C4A6E),
                          blurRadius: isSelected ? 18 : 14,
                          offset: const Offset(0, 8),
                        ),
                      ],
                    ),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            Container(
                              width: 42,
                              height: 42,
                              alignment: Alignment.center,
                              decoration: BoxDecoration(
                                color: Colors.white.withOpacity(isSelected ? 0.72 : 0.95),
                                borderRadius: BorderRadius.circular(14),
                              ),
                              child: Text(
                                _emoji(mood),
                                style: const TextStyle(fontSize: 22),
                              ),
                            ),
                            const Spacer(),
                            Container(
                              width: 36,
                              height: 36,
                              decoration: BoxDecoration(
                                color: Colors.white.withOpacity(0.82),
                                borderRadius: BorderRadius.circular(12),
                              ),
                              child: Icon(
                                _icon(mood),
                                size: 20,
                                color: const Color(0xFF245C8C),
                              ),
                            ),
                          ],
                        ),
                        const Spacer(),
                        Text(
                          mood,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: theme.textTheme.titleSmall?.copyWith(
                            fontWeight: FontWeight.w800,
                            color: const Color(0xFF16324F),
                          ),
                        ),
                        const SizedBox(height: 6),
                        AnimatedContainer(
                          duration: const Duration(milliseconds: 220),
                          padding: const EdgeInsets.symmetric(
                            horizontal: 10,
                            vertical: 6,
                          ),
                          decoration: BoxDecoration(
                            color: isSelected
                                ? Colors.white.withOpacity(0.72)
                                : const Color(0xFFF2F7FB),
                            borderRadius: BorderRadius.circular(999),
                          ),
                          child: Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              Icon(
                                isSelected
                                    ? Icons.check_circle_rounded
                                    : Icons.touch_app_rounded,
                                size: 14,
                                color: isSelected
                                    ? const Color(0xFF1B6B93)
                                    : const Color(0xFF6F8098),
                              ),
                              const SizedBox(width: 6),
                              Text(
                                isSelected ? 'Đã chọn' : 'Chạm để chọn',
                                style: theme.textTheme.bodySmall?.copyWith(
                                  color: const Color(0xFF6F8098),
                                  fontWeight: FontWeight.w700,
                                ),
                              ),
                            ],
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            );
          }).toList(),
        );
      },
    );
  }
}