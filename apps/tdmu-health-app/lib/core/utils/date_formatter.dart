import 'package:intl/intl.dart';

class DateFormatter {
  static String short(DateTime date) => DateFormat('dd/MM/yyyy').format(date);
  static String shortDateTime(DateTime date) => DateFormat('dd/MM/yyyy HH:mm').format(date);
}
