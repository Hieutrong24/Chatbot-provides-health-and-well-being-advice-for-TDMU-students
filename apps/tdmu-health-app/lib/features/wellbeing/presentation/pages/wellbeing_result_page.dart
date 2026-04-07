import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';
import '../controllers/wellbeing_controller.dart';
import '../widgets/score_card.dart';

class WellbeingResultPage extends ConsumerWidget {
  const WellbeingResultPage({super.key, required this.score});

  final int score;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final controller = ref.watch(wellbeingControllerProvider);
    final level = controller.levelForScore(score);
    final message = controller.recommendForScore(score).first;
    final isHigh = score > 7;
    final actions = controller.recommendForScore(score);

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFB),
      appBar: AppBar(
        elevation: 0,
        backgroundColor: Colors.transparent,
        foregroundColor: const Color(0xFF173D39),
        title: const Text('Kết quả đánh giá', style: TextStyle(fontWeight: FontWeight.w700)),
      ),
      body: Padding(
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            ScoreCard(score: score, level: level, message: message),
            const SizedBox(height: 16),
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(color: Colors.white, borderRadius: BorderRadius.circular(24)),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('Gợi ý tiếp theo', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
                  const SizedBox(height: 10),
                  ...actions.map((item) => Padding(
                        padding: const EdgeInsets.only(bottom: 8),
                        child: Row(
                          crossAxisAlignment: CrossAxisAlignment.start,
                          children: [
                            const Padding(
                              padding: EdgeInsets.only(top: 4),
                              child: Icon(Icons.check_circle_outline_rounded, size: 18, color: Color(0xFF2A9D8F)),
                            ),
                            const SizedBox(width: 8),
                            Expanded(child: Text(item)),
                          ],
                        ),
                      )),
                ],
              ),
            ),
            const Spacer(),
            AppButton(
              label: isHigh ? 'Mở hỗ trợ khẩn cấp' : 'Khám phá tài nguyên',
              onPressed: () => context.push(isHigh ? RouteNames.emergency : RouteNames.resources),
            ),
          ],
        ),
      ),
    );
  }
}
