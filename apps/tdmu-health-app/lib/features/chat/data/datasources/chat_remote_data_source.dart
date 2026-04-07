import 'package:dio/dio.dart';
import 'package:uuid/uuid.dart';

import '../../../../core/constants/storage_keys.dart';
import '../../../../core/network/dio_client.dart';
import '../../../../core/storage/local_cache_service.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../../domain/entities/chat_message_entity.dart';
import '../../domain/entities/chat_session_entity.dart';

class ChatRemoteDataSource {
  ChatRemoteDataSource({
    required DioClient dioClient,
    required SharedPrefsService sharedPrefsService,
    required LocalCacheService localCacheService,
  })  : _dio = dioClient.dio,
        _sharedPrefsService = sharedPrefsService,
        _localCacheService = localCacheService;

  final Dio _dio;
  final SharedPrefsService _sharedPrefsService;
  final LocalCacheService _localCacheService;
  final Uuid _uuid = const Uuid();

  static const String _chatSessionCacheKey = 'active_chat_session_id';

  Future<ChatSessionEntity> createSession() async {
    try {
      await _ensureAnonymousSessionAvailable();

      final response = await _dio.post(
        '/sessions',
        data: const {
          'title': 'Cuộc trò chuyện mới',
        },
      );

      final body = _asMap(response.data);
      final data = _asMap(body['data']);
      final sessionId = data['id']?.toString();

      if (sessionId == null || sessionId.isEmpty) {
        throw Exception('Không nhận được session_id từ API Gateway.');
      }

      _localCacheService.set<String>(_chatSessionCacheKey, sessionId);
      return ChatSessionEntity(sessionId: sessionId);
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể tạo phiên trò chuyện mới.',
        ),
      );
    }
  }

  Future<ChatMessageEntity> ask(String text) async {
    try {
      await _ensureAnonymousSessionAvailable();
      final cachedSessionId = _currentChatSessionId();

      try {
        return await _sendMessage(text, cachedSessionId);
      } on DioException catch (error) {
        final statusCode = error.response?.statusCode;

        if (statusCode == 404 && cachedSessionId != null) {
          _localCacheService.set<String>(_chatSessionCacheKey, '');
          return await _sendMessage(text, null);
        }

        return _buildErrorMessage(error);
      }
    } on DioException catch (error) {
      return _buildErrorMessage(error);
    } on Exception catch (error) {
      return ChatMessageEntity(
        id: _uuid.v4(),
        text: _cleanExceptionMessage(error),
        isUser: false,
        citations: const [],
        isCrisis: false,
      );
    }
  }

  Future<void> submitFeedback(String messageId, bool isHelpful) async {}

  Future<ChatMessageEntity> _sendMessage(String text, String? sessionId) async {
    final response = await _dio.post(
      '/chat/messages',
      data: {
        'session_id': sessionId,
        'message': text,
      },
    );

    final body = _asMap(response.data);
    final data = _asMap(body['data']);

    final returnedSessionId = data['session_id']?.toString();
    if (returnedSessionId != null && returnedSessionId.isNotEmpty) {
      _localCacheService.set<String>(_chatSessionCacheKey, returnedSessionId);
    }

    final replyText = data['reply']?.toString().trim();
    final citations = _extractCitations(data['citations']);
    final risk = _asMap(data['risk']);

    final requiresEscalation =
        risk['requires_escalation'] == true ||
            risk['level']?.toString().toLowerCase() == 'high';

    return ChatMessageEntity(
      id: _uuid.v4(),
      text: replyText == null || replyText.isEmpty
          ? 'Máy chủ đã phản hồi nhưng không có nội dung.'
          : replyText,
      isUser: false,
      citations: citations,
      isCrisis: requiresEscalation,
    );
  }

  Future<void> _ensureAnonymousSessionAvailable() async {
    final existingSessionId = await _sharedPrefsService.getString(StorageKeys.sessionId);
    if (existingSessionId != null && existingSessionId.isNotEmpty) {
      return;
    }

    final response = await _dio.post('/auth/anonymous-session');
    final body = _asMap(response.data);
    final data = _asMap(body['data']);
    final sessionId = data['anon_session_id']?.toString();

    if (sessionId != null && sessionId.isNotEmpty) {
      await _sharedPrefsService.setString(StorageKeys.sessionId, sessionId);
    }
  }

  String? _currentChatSessionId() {
    final value = _localCacheService.get<String>(_chatSessionCacheKey);
    if (value == null || value.trim().isEmpty) {
      return null;
    }
    return value;
  }

  List<String> _extractCitations(Object? raw) {
    if (raw is! List) {
      return const [];
    }

    final results = <String>[];

    for (final item in raw) {
      if (item is String) {
        final value = item.trim();
        if (value.isNotEmpty) {
          results.add(value);
        }
        continue;
      }

      if (item is Map) {
        final title = item['title']?.toString().trim();
        final excerpt = item['excerpt']?.toString().trim();

        if (title != null && title.isNotEmpty && excerpt != null && excerpt.isNotEmpty) {
          results.add('$title: $excerpt');
          continue;
        }

        if (title != null && title.isNotEmpty) {
          results.add(title);
        }
      }
    }

    return results;
  }

  ChatMessageEntity _buildErrorMessage(DioException error) {
    final statusCode = error.response?.statusCode;

    if (statusCode == 403) {
      return ChatMessageEntity(
        id: _uuid.v4(),
        text: _readableErrorMessage(
          error,
          fallback: 'Bạn cần hoàn tất biểu mẫu chấp thuận trước khi sử dụng tính năng trò chuyện.',
        ),
        isUser: false,
        citations: const [],
        isCrisis: false,
      );
    }

    if (statusCode == 401) {
      return ChatMessageEntity(
        id: _uuid.v4(),
        text: 'Phiên làm việc hiện không hợp lệ. Hãy thử vào lại ứng dụng hoặc tạo lại phiên.',
        isUser: false,
        citations: const [],
        isCrisis: false,
      );
    }

    return ChatMessageEntity(
      id: _uuid.v4(),
      text: _readableErrorMessage(
        error,
        fallback: 'Không thể kết nối đến API Gateway. Hãy kiểm tra backend và thử lại.',
      ),
      isUser: false,
      citations: const [],
      isCrisis: false,
    );
  }

  Map<String, dynamic> _asMap(Object? value) {
    if (value is Map<String, dynamic>) {
      return value;
    }
    if (value is Map) {
      return value.map((key, value) => MapEntry(key.toString(), value));
    }
    return <String, dynamic>{};
  }

  String _readableErrorMessage(DioException error, {required String fallback}) {
    final data = error.response?.data;
    if (data is Map) {
      final message = data['message']?.toString();
      if (message != null && message.isNotEmpty) {
        return message;
      }
    }

    if (error.type == DioExceptionType.connectionError ||
        error.type == DioExceptionType.connectionTimeout ||
        error.type == DioExceptionType.receiveTimeout ||
        error.type == DioExceptionType.sendTimeout) {
      return 'Không kết nối được API Gateway. Hãy kiểm tra backend và API_BASE_URL.';
    }

    return fallback;
  }

  String _cleanExceptionMessage(Object error) {
    final raw = error.toString();
    if (raw.startsWith('Exception: ')) {
      return raw.substring('Exception: '.length);
    }
    return raw;
  }
}