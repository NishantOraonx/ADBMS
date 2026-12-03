// Run in mongosh after selecting/creating the database.
use student_performance_feedback;
db.createCollection("student_feedback");
db.student_feedback.createIndex({student_roll_no: 1});
db.student_feedback.createIndex({course_code: 1, submitted_at: -1});

// Import sample docs from terminal (outside mongosh):
// mongoimport --db student_performance_feedback --collection student_feedback --file mongodb/feedback_documents.json --jsonArray

// Demonstration queries:
db.student_feedback.find({student_roll_no: "2601940002"}).pretty();
db.student_feedback.find({rating: {$gte: 4}}).sort({submitted_at: -1}).pretty();
db.student_feedback.aggregate([
  {$group: {_id: "$course_code", average_rating: {$avg: "$rating"}, feedback_count: {$sum: 1}}},
  {$sort: {average_rating: -1}}
]);
