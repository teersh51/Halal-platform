import 'package:intl/intl.dart';

class FormatUtils {
  static final currencyFormat = NumberFormat.currency(symbol: '\$', decimalDigits: 2);
  static final percentFormat = NumberFormat.percentPattern();
  static final dateFormat = DateFormat('MMM d, yyyy');
  static final dateTimeFormat = DateFormat('MMM d, yyyy h:mm a');

  static String currency(double value) => currencyFormat.format(value);
  static String percentage(double value) => '${(value * 100).toStringAsFixed(1)}%';
  static String date(DateTime date) => dateFormat.format(date);
  static String dateTime(DateTime date) => dateTimeFormat.format(date);
}
