import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';
import '../../../../core/widgets/section_card.dart';

class PrivacyNoticePage extends StatelessWidget {
  const PrivacyNoticePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFB),
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        elevation: 0,
      ),
      body: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
              decoration: BoxDecoration(
                color: const Color(0xFFE3F6F2),
                borderRadius: BorderRadius.circular(999),
              ),
              child: const Text(
                'Bảo mật & đồng thuận',
                style: TextStyle(
                  fontSize: 12.5,
                  fontWeight: FontWeight.w700,
                  color: Color(0xFF1E8475),
                ),
              ),
            ),
            const SizedBox(height: 16),
            Text(
              'Quyền riêng tư và đồng thuận',
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                fontWeight: FontWeight.w800,
                color: const Color(0xFF173B39),
              ),
            ),
            const SizedBox(height: 12),
            Text(
              'Vui lòng đọc nhanh các nguyên tắc trước khi tiếp tục sử dụng hệ thống.',
              style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                color: const Color(0xFF5A7471),
                height: 1.5,
              ),
            ),
            const SizedBox(height: 18),
            const SectionCard(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  _PrivacyItem(
                    icon: Icons.person_off_rounded,
                    iconColor: Color(0xFF5AA9E6),
                    title: 'Không yêu cầu thông tin định danh',
                    description: 'Không yêu cầu tên, MSSV, số điện thoại hoặc email để sử dụng dịch vụ.',
                  ),
                  SizedBox(height: 14),
                  _PrivacyItem(
                    icon: Icons.shield_rounded,
                    iconColor: Color(0xFF45B39D),
                    title: 'Dữ liệu được bảo vệ',
                    description: 'Dữ liệu phiên trò chuyện được giả danh hóa và chỉ dùng cho mục đích cải thiện hệ thống.',
                  ),
                  SizedBox(height: 14),
                  _PrivacyItem(
                    icon: Icons.warning_amber_rounded,
                    iconColor: Color(0xFFFFB74D),
                    title: 'Ưu tiên an toàn khi có nguy cơ cao',
                    description: 'Khi phát hiện dấu hiệu nguy cơ cao, ứng dụng sẽ ưu tiên hiển thị thông tin liên hệ khẩn cấp.',
                  ),
                  SizedBox(height: 14),
                  _PrivacyItem(
                    icon: Icons.logout_rounded,
                    iconColor: Color(0xFF8E9AFD),
                    title: 'Bạn có quyền dừng lại',
                    description: 'Bạn có thể ngừng sử dụng bất cứ lúc nào.',
                  ),
                ],
              ),
            ),
            const Spacer(),
            AppButton(
              label: 'Tôi đã hiểu',
              onPressed: () => context.push(RouteNames.consent),
            ),
          ],
        ),
      ),
    );
  }
}

class _PrivacyItem extends StatelessWidget {
  const _PrivacyItem({
    required this.icon,
    required this.iconColor,
    required this.title,
    required this.description,
  });

  final IconData icon;
  final Color iconColor;
  final String title;
  final String description;

  @override
  Widget build(BuildContext context) {
    return Row(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Container(
          height: 46,
          width: 46,
          decoration: BoxDecoration(
            color: iconColor.withOpacity(0.12),
            borderRadius: BorderRadius.circular(14),
          ),
          child: Icon(icon, color: iconColor, size: 24),
        ),
        const SizedBox(width: 12),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                title,
                style: Theme.of(context).textTheme.titleMedium?.copyWith(
                  fontWeight: FontWeight.w700,
                  color: const Color(0xFF214542),
                ),
              ),
              const SizedBox(height: 4),
              Text(
                description,
                style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                  height: 1.5,
                  color: const Color(0xFF5D7572),
                ),
              ),
            ],
          ),
        ),
      ],
    );
  }
}