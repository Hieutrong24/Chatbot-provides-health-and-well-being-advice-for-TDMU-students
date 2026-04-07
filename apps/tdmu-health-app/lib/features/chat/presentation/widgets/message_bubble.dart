import 'package:flutter/material.dart';

import '../../domain/entities/chat_message_entity.dart';

class MessageBubble extends StatelessWidget {
  const MessageBubble({
    super.key,
    required this.message,
  });

  final ChatMessageEntity message;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final isUser = message.isUser;

    final alignment = isUser ? Alignment.centerRight : Alignment.centerLeft;

    final bubbleGradient = isUser
        ? const LinearGradient(
      begin: Alignment.topLeft,
      end: Alignment.bottomRight,
      colors: [
        Color(0xFF4E327F),
        Color(0xFF6E4FA8),
        Color(0xFFD98DC3),
      ],
    )
        : const LinearGradient(
      begin: Alignment.topLeft,
      end: Alignment.bottomRight,
      colors: [
        Color(0xFFFFFFFF),
        Color(0xFFFFF8FD),
        Color(0xFFF7EFFA),
      ],
    );

    final label = isUser ? 'Bạn' : 'TDMU Care';
    final labelColor =
    isUser ? const Color(0xFF755DA2) : const Color(0xFF9A84AF);
    final textColor = isUser ? Colors.white : const Color(0xFF34244F);

    return Align(
      alignment: alignment,
      child: Container(
        margin: const EdgeInsets.symmetric(vertical: 7),
        child: Column(
          crossAxisAlignment:
          isUser ? CrossAxisAlignment.end : CrossAxisAlignment.start,
          children: [
            Padding(
              padding: const EdgeInsets.only(left: 10, right: 10, bottom: 5),
              child: Text(
                label,
                style: theme.textTheme.bodySmall?.copyWith(
                  color: labelColor,
                  fontWeight: FontWeight.w700,
                ),
              ),
            ),
            Container(
              constraints: BoxConstraints(
                maxWidth: MediaQuery.of(context).size.width * 0.78,
              ),
              padding: const EdgeInsets.fromLTRB(16, 14, 16, 14),
              decoration: BoxDecoration(
                gradient: bubbleGradient,
                borderRadius: BorderRadius.only(
                  topLeft: const Radius.circular(26),
                  topRight: const Radius.circular(26),
                  bottomLeft: Radius.circular(isUser ? 26 : 10),
                  bottomRight: Radius.circular(isUser ? 10 : 26),
                ),
                border: isUser
                    ? null
                    : Border.all(
                  color: const Color(0xFFE8DDF2),
                ),
                boxShadow: [
                  BoxShadow(
                    color: isUser
                        ? const Color(0x2251348E)
                        : const Color(0x105B3F98),
                    blurRadius: 22,
                    offset: const Offset(0, 10),
                  ),
                ],
              ),
              child: Text(
                message.text,
                style: theme.textTheme.bodyMedium?.copyWith(
                  color: textColor,
                  height: 1.55,
                  fontWeight: FontWeight.w500,
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}