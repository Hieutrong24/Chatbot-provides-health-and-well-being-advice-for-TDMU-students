import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';
import '../../../../core/widgets/section_card.dart';
import '../../domain/entities/consent_entity.dart';
import '../controllers/onboarding_controller.dart';
import '../widgets/consent_checkbox_group.dart';

class ConsentPage extends ConsumerStatefulWidget {
  const ConsentPage({super.key});

  @override
  ConsumerState<ConsentPage> createState() => _ConsentPageState();
}

class _ConsentPageState extends ConsumerState<ConsentPage> {
  bool acceptedPrivacy = false;
  bool acceptedSupport = false;
  bool acceptedEmergency = false;
  bool loading = false;

  @override
  Widget build(BuildContext context) {
    final isValid = acceptedPrivacy && acceptedSupport && acceptedEmergency;

    return Scaffold(
      backgroundColor: const Color(0xFFF4FBFB),
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        elevation: 0,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
              decoration: BoxDecoration(
                color: const Color(0xFFE6F7F4),
                borderRadius: BorderRadius.circular(999),
              ),
              child: const Text(
                'Bước cuối trước khi bắt đầu',
                style: TextStyle(
                  fontSize: 12.5,
                  fontWeight: FontWeight.w700,
                  color: Color(0xFF208676),
                ),
              ),
            ),
            const SizedBox(height: 16),
            Text(
              'Biểu mẫu chấp thuận điện tử',
              style: Theme.of(context).textTheme.headlineSmall?.copyWith(
                fontWeight: FontWeight.w800,
                color: const Color(0xFF173D39),
                height: 1.2,
              ),
            ),
            const SizedBox(height: 12),
            const SectionCard(
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  _InfoBadge(),
                  SizedBox(width: 12),
                  Expanded(
                    child: Text(
                      'Trước khi bắt đầu, vui lòng xác nhận bạn đã đọc và đồng ý với các điều khoản sử dụng dữ liệu, phạm vi hỗ trợ và quy trình khẩn cấp.',
                      style: TextStyle(
                        height: 1.55,
                        color: Color(0xFF56706D),
                      ),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 16),
            SectionCard(
              child: ConsentCheckboxGroup(
                acceptedPrivacy: acceptedPrivacy,
                acceptedSupportScope: acceptedSupport,
                acceptedEmergencyNotice: acceptedEmergency,
                onPrivacyChanged: (v) => setState(() => acceptedPrivacy = v),
                onSupportChanged: (v) => setState(() => acceptedSupport = v),
                onEmergencyChanged: (v) => setState(() => acceptedEmergency = v),
              ),
            ),
            const SizedBox(height: 20),
            AnimatedContainer(
              duration: const Duration(milliseconds: 250),
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: isValid
                    ? const Color(0xFFE8F8F4)
                    : const Color(0xFFF1F6F6),
                borderRadius: BorderRadius.circular(18),
                border: Border.all(
                  color: isValid
                      ? const Color(0xFFB9E7DA)
                      : const Color(0xFFDDE8E8),
                ),
              ),
              child: Row(
                children: [
                  Icon(
                    isValid
                        ? Icons.check_circle_rounded
                        : Icons.info_outline_rounded,
                    color: isValid
                        ? const Color(0xFF2A9D8F)
                        : const Color(0xFF8AA3A0),
                  ),
                  const SizedBox(width: 10),
                  Expanded(
                    child: Text(
                      isValid
                          ? 'Bạn đã hoàn tất các xác nhận cần thiết.'
                          : 'Vui lòng chọn đủ 3 mục để tiếp tục.',
                      style: const TextStyle(
                        fontWeight: FontWeight.w600,
                        color: Color(0xFF496360),
                      ),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 20),
            AppButton(
              label: 'Bắt đầu sử dụng',
              isLoading: loading,
              onPressed: !isValid
                  ? null
                  : () async {
                setState(() => loading = true);
                final consent = ConsentEntity(
                  acceptedPrivacy: acceptedPrivacy,
                  acceptedSupportScope: acceptedSupport,
                  acceptedEmergencyNotice: acceptedEmergency,
                );
                await ref.read(onboardingControllerProvider).submitConsent(consent);
                if (!mounted) return;
                setState(() => loading = false);
                context.go(RouteNames.home);
              },
            ),
          ],
        ),
      ),
    );
  }
}

class _InfoBadge extends StatelessWidget {
  const _InfoBadge();

  @override
  Widget build(BuildContext context) {
    return Container(
      height: 42,
      width: 42,
      decoration: BoxDecoration(
        color: const Color(0xFFDBF4EF),
        borderRadius: BorderRadius.circular(14),
      ),
      child: const Icon(
        Icons.verified_user_rounded,
        color: Color(0xFF2A9D8F),
        size: 24,
      ),
    );
  }
}


