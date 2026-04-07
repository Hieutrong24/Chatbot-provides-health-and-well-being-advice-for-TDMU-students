import 'package:flutter/material.dart';

class ConsentCheckboxGroup extends StatelessWidget {
  const ConsentCheckboxGroup({
    super.key,
    required this.acceptedPrivacy,
    required this.acceptedSupportScope,
    required this.acceptedEmergencyNotice,
    required this.onPrivacyChanged,
    required this.onSupportChanged,
    required this.onEmergencyChanged,
  });

  final bool acceptedPrivacy;
  final bool acceptedSupportScope;
  final bool acceptedEmergencyNotice;
  final ValueChanged<bool> onPrivacyChanged;
  final ValueChanged<bool> onSupportChanged;
  final ValueChanged<bool> onEmergencyChanged;

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        _ConsentTile(
          value: acceptedPrivacy,
          onChanged: onPrivacyChanged,
          icon: Icons.lock_outline_rounded,
          iconColor: const Color(0xFF4DAA9A),
          title: 'Tôi đã đọc và đồng ý với điều khoản bảo mật dữ liệu.',
        ),
        const SizedBox(height: 12),
        _ConsentTile(
          value: acceptedSupportScope,
          onChanged: onSupportChanged,
          icon: Icons.health_and_safety_outlined,
          iconColor: const Color(0xFF5AA9E6),
          title: 'Tôi hiểu hệ thống chỉ hỗ trợ cấp độ 1, không thay thế chuyên gia.',
        ),
        const SizedBox(height: 12),
        _ConsentTile(
          value: acceptedEmergencyNotice,
          onChanged: onEmergencyChanged,
          icon: Icons.emergency_outlined,
          iconColor: const Color(0xFFFFB95E),
          title: 'Tôi hiểu khi có nguy cơ cao, hệ thống sẽ ưu tiên hướng dẫn hỗ trợ khẩn cấp.',
        ),
      ],
    );
  }
}

class _ConsentTile extends StatelessWidget {
  const _ConsentTile({
    required this.value,
    required this.onChanged,
    required this.icon,
    required this.iconColor,
    required this.title,
  });

  final bool value;
  final ValueChanged<bool> onChanged;
  final IconData icon;
  final Color iconColor;
  final String title;

  @override
  Widget build(BuildContext context) {
    return InkWell(
      borderRadius: BorderRadius.circular(18),
      onTap: () => onChanged(!value),
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 220),
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(
          color: value ? const Color(0xFFEAF8F5) : const Color(0xFFF9FCFC),
          borderRadius: BorderRadius.circular(18),
          border: Border.all(
            color: value ? const Color(0xFFBCE5DA) : const Color(0xFFDCEAEA),
            width: 1.2,
          ),
          boxShadow: value
              ? [
            BoxShadow(
              color: const Color(0xFF2A9D8F).withOpacity(0.08),
              blurRadius: 14,
              offset: const Offset(0, 6),
            ),
          ]
              : [],
        ),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Container(
              height: 42,
              width: 42,
              decoration: BoxDecoration(
                color: iconColor.withOpacity(0.12),
                borderRadius: BorderRadius.circular(14),
              ),
              child: Icon(icon, color: iconColor, size: 22),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Padding(
                padding: const EdgeInsets.only(top: 2),
                child: Text(
                  title,
                  style: Theme.of(context).textTheme.bodyMedium?.copyWith(
                    height: 1.45,
                    fontWeight: FontWeight.w600,
                    color: const Color(0xFF355755),
                  ),
                ),
              ),
            ),
            Checkbox(
              value: value,
              onChanged: (v) => onChanged(v ?? false),
              activeColor: const Color(0xFF2A9D8F),
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(6),
              ),
            ),
          ],
        ),
      ),
    );
  }
}