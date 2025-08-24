def show_quiz():
    st.markdown('<h2 class="section-header">🎯 Assessment Quiz</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="concept-box">
    <h3>Final Assessment - Forces and Motion</h3>
    <p>This comprehensive assessment includes multiple choice, calculations, and written response questions. 
    Show all working for calculation questions and write in complete sentences for written responses.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Quiz type selection
    quiz_type = st.selectbox("Choose assessment type:", [
        "Quick Quiz (Multiple Choice)",
        "Comprehensive Assessment (Mixed Question Types)"
    ])
    
    if quiz_type == "Quick Quiz (Multiple Choice)":
        show_multiple_choice_quiz()
    else:
        show_comprehensive_assessment()

def show_multiple_choice_quiz():
    # Initialize quiz state
    if 'quiz_started' not in st.session_state:
        st.session_state.quiz_started = False
        st.session_state.quiz_answers = {}
        st.session_state.quiz_score = 0
        st.session_state.quiz_submitted = False
    
    # Quiz questions (existing multiple choice questions)
    quiz_questions = [
        {
            "q": "A 5 kg object experiences a net force of 20 N. What is its acceleration?",
            "options": ["4 m/s²", "15 m/s²", "25 m/s²", "100 m/s²"],
            "correct": 0,
            "explanation": "Using F = ma: a = F/m = 20 N / 5 kg = 4 m/s²"
        },
        {
            "q": "Which statement best describes Newton's First Law?",
            "options": [
                "F = ma",
                "For every action there is an equal and opposite reaction",
                "An object at rest stays at rest unless acted upon by an unbalanced force",
                "Heavier objects fall faster"
            ],
            "correct": 2,
            "explanation": "Newton's First Law is the Law of Inertia - objects resist changes in motion."
        },
        {
            "q": "If you push a box with 30 N of force and friction opposes with 20 N, what is the net force?",
            "options": ["50 N", "10 N forward", "10 N backward", "0 N"],
            "correct": 1,
            "explanation": "Net force = Applied force - Friction = 30 N - 20 N = 10 N in the direction of push."
        },
        {
            "q": "According to Newton's Third Law, when you walk forward, what happens?",
            "options": [
                "You push forward on the ground",
                "You push backward on the ground, and it pushes forward on you", 
                "The ground pulls you forward",
                "Friction prevents you from moving"
            ],
            "correct": 1,
            "explanation": "You push backward on the ground (action), and the ground pushes forward on you (reaction), propelling you forward."
        },
        {
            "q": "An object moving at constant velocity has:",
            "options": [
                "No forces acting on it",
                "Balanced forces acting on it",
                "Unbalanced forces acting on it", 
                "Only gravitational force acting on it"
            ],
            "correct": 1,
            "explanation": "By Newton's First Law, constant velocity means zero acceleration, which requires balanced (net zero) forces."
        },
        {
            "q": "Which force always acts toward the center of Earth?",
            "options": ["Normal force", "Friction", "Weight (gravitational force)", "Applied force"],
            "correct": 2,
            "explanation": "Weight is the gravitational force that always pulls objects toward Earth's center."
        },
        {
            "q": "If the mass of an object doubles but the net force stays the same, the acceleration:",
            "options": ["Doubles", "Stays the same", "Halves", "Becomes zero"],
            "correct": 2,
            "explanation": "From F = ma: if F is constant and m doubles, then a = F/(2m) = (1/2)(F/m), so acceleration halves."
        },
        {
            "q": "A book sits on a table. The forces acting on the book are:",
            "options": [
                "Only weight downward",
                "Weight downward and normal force upward",
                "Only normal force upward",
                "Weight and friction"
            ],
            "correct": 1,
            "explanation": "The book experiences weight (gravity) pulling it down and normal force from the table pushing it up. These forces balance."
        }
    ]
    
    # Start quiz button
    if not st.session_state.quiz_started:
        if st.button("🎯 Start Quick Quiz"):
            st.session_state.quiz_started = True
            st.rerun()
    
    # Display quiz
    if st.session_state.quiz_started and not st.session_state.quiz_submitted:
        st.markdown("### Answer all questions below:")
        
        for i, question in enumerate(quiz_questions):
            st.markdown(f"**{i+1}. {question['q']}**")
            
            answer = st.radio(
                f"Select your answer for question {i+1}:",
                question['options'],
                key=f"quiz_q_{i}"
            )
            
            st.session_state.quiz_answers[i] = question['options'].index(answer)
            st.markdown("---")
        
        # Submit button
        if st.button("📝 Submit Quiz"):
            # Calculate score
            score = 0
            for i, question in enumerate(quiz_questions):
                if st.session_state.quiz_answers[i] == question['correct']:
                    score += 1
            
            st.session_state.quiz_score = score
            st.session_state.quiz_submitted = True
            st.rerun()
    
    # Show results
    if st.session_state.quiz_submitted:
        score = st.session_state.quiz_score
        total = len(quiz_questions)
        percentage = (score / total) * 100
        
        st.markdown(f"""
        <div style="background: linear-gradient(90deg, #4CAF50, #45a049); color: white; padding: 2rem; border-radius: 15px; text-align: center; margin: 2rem 0;">
        <h2>🎉 Quiz Complete!</h2>
        <h3>Your Score: {score}/{total} ({percentage:.1f}%)</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Performance feedback
        if percentage >= 90:
            st.success("🌟 Excellent! You have mastered forces and motion!")
        elif percentage >= 70:
            st.success("👍 Good job! You understand most of the concepts well.")
        elif percentage >= 50:
            st.warning("📚 Not bad, but review the concepts and try again.")
        else:
            st.error("📖 You need more practice. Review the lessons and retake the quiz.")
        
        # Detailed feedback
        st.markdown("### 📋 Detailed Results:")
        
        for i, question in enumerate(quiz_questions):
            user_answer = st.session_state.quiz_answers[i]
            correct_answer = question['correct']
            
            if user_answer == correct_answer:
                st.markdown(f"**{i+1}.** ✅ Correct - {question['explanation']}")
            else:
                st.markdown(f"**{i+1}.** ❌ Incorrect")
                st.markdown(f"   - Your answer: {question['options'][user_answer]}")
                st.markdown(f"   - Correct answer: {question['options'][correct_answer]}")
                st.markdown(f"   - Explanation: {question['explanation']}")
        
        # Reset button
        if st.button("🔄 Retake Quiz"):
            st.session_state.quiz_started = False
            st.session_state.quiz_answers = {}
            st.session_state.quiz_score = 0
            st.session_state.quiz_submitted = False
            st.rerun()

def show_comprehensive_assessment():
    st.markdown("### 📚 Comprehensive Assessment")
    st.markdown("**Total: 50 marks** | **Time: 45 minutes** | **Instructions: Answer ALL questions**")
    
    # Initialize assessment state
    if 'assessment_started' not in st.session_state:
        st.session_state.assessment_started = False
        st.session_state.assessment_answers = {}
        st.session_state.assessment_submitted = False
    
    if not st.session_state.assessment_started:
        if st.button("📝 Begin Comprehensive Assessment"):
            st.session_state.assessment_started = True
            st.rerun()
        return
    
    if st.session_state.assessment_started and not st.session_state.assessment_submitted:
        
        # Section A: Multiple Choice (20 marks)
        st.markdown("## Section A: Multiple Choice Questions (20 marks)")
        st.markdown("*Choose the best answer for each question. Each question is worth 2 marks.*")
        
        mc_questions = [
            {
                "q": "What is the unit of force?",
                "options": ["kg", "m/s²", "N", "J"],
                "correct": 2,
                "marks": 2
            },
            {
                "q": "Newton's Second Law states that F = ma. What does 'a' represent?",
                "options": ["Area", "Acceleration", "Amplitude", "Angle"],
                "correct": 1,
                "marks": 2
            },
            {
                "q": "A car travels at constant speed. The forces acting on it are:",
                "options": ["Unbalanced", "Balanced", "Zero", "Increasing"],
                "correct": 1,
                "marks": 2
            },
            {
                "q": "Which is an example of Newton's Third Law?",
                "options": ["A ball rolling down a hill", "Walking forward", "A book on a table", "Car braking"],
                "correct": 1,
                "marks": 2
            },
            {
                "q": "Inertia is the tendency of an object to:",
                "options": ["Speed up", "Slow down", "Resist changes in motion", "Fall down"],
                "correct": 2,
                "marks": 2
            }
        ]
        
        for i, q in enumerate(mc_questions):
            st.markdown(f"**A{i+1}.** {q['q']} ({q['marks']} marks)")
            answer = st.radio(f"", q['options'], key=f"mc_q_{i}")
            st.session_state.assessment_answers[f"mc_{i}"] = q['options'].index(answer)
            st.markdown("---")
        
        # Section B: Calculations (15 marks)
        st.markdown("## Section B: Calculations (15 marks)")
        st.markdown("*Show all working. Include correct units in your final answers.*")
        
        calc_questions = [
            {
                "q": "A 20 kg object experiences a net force of 100 N. Calculate its acceleration.",
                "marks": 5,
                "answer": 5.0,
                "unit": "m/s²",
                "working": "F = ma\na = F/m\na = 100 N ÷ 20 kg = 5 m/s²"
            },
            {
                "q": "Forces of 50 N east and 30 N west act on an object. Calculate the net force and state its direction.",
                "marks": 5,
                "answer": 20,
                "unit": "N east",
                "working": "Net force = 50 N - 30 N = 20 N east"
            },
            {
                "q": "What force is needed to accelerate a 15 kg mass at 4 m/s²?",
                "marks": 5,
                "answer": 60,
                "unit": "N",
                "working": "F = ma\nF = 15 kg × 4 m/s² = 60 N"
            }
        ]
        
        for i, q in enumerate(calc_questions):
            st.markdown(f"**B{i+1}.** {q['q']} ({q['marks']} marks)")
            
            # Working area
            working = st.text_area(f"Show your working:", key=f"calc_working_{i}", height=80)
            st.session_state.assessment_answers[f"calc_working_{i}"] = working
            
            # Answer inputs
            col1, col2 = st.columns(2)
            with col1:
                answer = st.number_input(f"Final answer:", key=f"calc_answer_{i}", step=0.1)
                st.session_state.assessment_answers[f"calc_answer_{i}"] = answer
            with col2:
                unit = st.text_input(f"Units:", key=f"calc_unit_{i}")
                st.session_state.assessment_answers[f"calc_unit_{i}"] = unit
            
            st.markdown("---")
        
        # Section C: Written Response (15 marks)
        st.markdown("## Section C: Written Response Questions (15 marks)")
        st.markdown("*Answer in complete sentences. Use scientific terminology correctly.*")
        
        written_questions = [
            {
                "q": "Explain why wearing a seatbelt is important using Newton's First Law. Include the concepts of inertia and unbalanced forces in your answer.",
                "marks": 5,
                "key_points": ["Newton's First Law/inertia", "Body continues moving when car stops", "Seatbelt provides unbalanced force", "Safety explanation"]
            },
            {
                "q": "A rocket accelerates upward during launch. Explain how this demonstrates Newton's Third Law. Include the action-reaction pair in your answer.",
                "marks": 5,
                "key_points": ["Newton's Third Law", "Action: rocket pushes gases down", "Reaction: gases push rocket up", "Equal and opposite forces"]
            },
            {
                "q": "Compare what happens to two identical balls when different forces are applied to them. Use Newton's Second Law (F = ma) to explain why their accelerations differ.",
                "marks": 5,
                "key_points": ["F = ma relationship", "Same mass, different forces", "Acceleration proportional to force", "Larger force = larger acceleration"]
            }
        ]
        
        for i, q in enumerate(written_questions):
            st.markdown(f"**C{i+1}.** {q['q']} ({q['marks']} marks)")
            response = st.text_area(f"Your answer:", key=f"written_{i}", height=120)
            st.session_state.assessment_answers[f"written_{i}"] = response
            st.markdown("---")
        
        # Submit button
        if st.button("📤 Submit Assessment"):
            st.session_state.assessment_submitted = True
            st.rerun()
    
    # Show detailed results and marking
    if st.session_state.assessment_submitted:
        st.markdown("## 📊 Assessment Results and Feedback")
        
        total_marks = 0
        max_marks = 50
        
        # Section A Results
        st.markdown("### Section A: Multiple Choice - Results")
        mc_score = 0
        mc_questions = [
            {"correct": 2, "marks": 2}, {"correct": 1, "marks": 2}, {"correct": 1, "marks": 2}, 
            {"correct": 1, "marks": 2}, {"correct": 2, "marks": 2}
        ]
        
        for i, q in enumerate(mc_questions):
            user_answer = st.session_state.assessment_answers.get(f"mc_{i}", 0)
            if user_answer == q['correct']:
                mc_score += q['marks']
                st.success(f"A{i+1}: ✅ Correct ({q['marks']}/{q['marks']} marks)")
            else:
                st.error(f"A{i+1}: ❌ Incorrect (0/{q['marks']} marks)")
        
        total_marks += mc_score
        st.info(f"**Section A Total: {mc_score}/10 marks**")
        
        # Section B Results
        st.markdown("### Section B: Calculations - Results and Mark Schemes")
        calc_score = 0
        calc_questions = [
            {"answer": 5.0, "unit": "m/s²", "marks": 5, "working": "F = ma\na = F/m\na = 100 N ÷ 20 kg = 5 m/s²"},
            {"answer": 20, "unit": "N east", "marks": 5, "working": "Net force = 50 N - 30 N = 20 N east"},
            {"answer": 60, "unit": "N", "marks": 5, "working": "F = ma\nF = 15 kg × 4 m/s² = 60 N"}
        ]
        
        for i, q in enumerate(calc_questions):
            st.markdown(f"**B{i+1} - Marking ({q['marks']} marks total)**")
            
            user_answer = st.session_state.assessment_answers.get(f"calc_answer_{i}", 0)
            user_unit = st.session_state.assessment_answers.get(f"calc_unit_{i}", "")
            user_working = st.session_state.assessment_answers.get(f"calc_working_{i}", "")
            
            question_score = 0
            
            # Check answer (3 marks)
            if abs(user_answer - q['answer']) < 0.1:
                st.success("✅ Correct numerical answer (3 marks)")
                question_score += 3
            else:
                st.error(f"❌ Incorrect answer. Expected: {q['answer']} (0 marks for answer)")
            
            # Check units (1 mark)
            if q['unit'].lower() in user_unit.lower():
                st.success("✅ Correct units (1 mark)")
                question_score += 1
            else:
                st.error(f"❌ Incorrect/missing units. Expected: {q['unit']} (0 marks for units)")
            
            # Check working (1 mark)
            if user_working.strip() and len(user_working) > 10:
                st.success("✅ Working shown (1 mark)")
                question_score += 1
            else:
                st.warning("⚠️ Little/no working shown (0 marks for working)")
            
            # Show model answer
            with st.expander(f"Model Answer for B{i+1}"):
                st.code(q['working'])
            
            calc_score += question_score
            st.info(f"**B{i+1} Score: {question_score}/{q['marks']} marks**")
            st.markdown("---")
        
        total_marks += calc_score
        st.info(f"**Section B Total: {calc_score}/15 marks**")
        
        # Section C Results
        st.markdown("### Section C: Written Response - Results and Feedback")
        written_score = 0
        written_questions = [
            {
                "marks": 5,
                "key_points": ["Newton's First Law/inertia", "Body continues moving when car stops", "Seatbelt provides unbalanced force", "Safety explanation"],
                "sample": "When a car suddenly stops, your body has inertia (Newton's First Law) and wants to keep moving forward at the same speed. Without a seatbelt, there's no unbalanced force to stop your body, so you continue moving and could hit the dashboard. The seatbelt provides the unbalanced force needed to stop your body with the car, preventing injury."
            },
            {
                "marks": 5, 
                "key_points": ["Newton's Third Law", "Action: rocket pushes gases down", "Reaction: gases push rocket up", "Equal and opposite forces"],
                "sample": "Newton's Third Law states that for every action there's an equal and opposite reaction. The action is the rocket pushing hot exhaust gases downward with great force. The reaction is the gases pushing back on the rocket with equal force upward. This upward force accelerates the rocket, demonstrating the action-reaction principle."
            },
            {
                "marks": 5,
                "key_points": ["F = ma relationship", "Same mass, different forces", "Acceleration proportional to force", "Larger force = larger acceleration"],
                "sample": "Newton's Second Law (F = ma) shows that acceleration is proportional to force when mass is constant. If both balls have the same mass but different forces are applied, the ball with the larger force will have larger acceleration (a = F/m). For example, if one ball experiences 10 N and another 20 N, the second ball will accelerate twice as fast."
            }
        ]
        
        for i, q in enumerate(written_questions):
            st.markdown(f"**C{i+1} - Assessment ({q['marks']} marks)**")
            
            user_response = st.session_state.assessment_answers.get(f"written_{i}", "")
            
            if user_response.strip():
                # Simple keyword-based scoring
                response_lower = user_response.lower()
                points_covered = 0
                feedback = []
                
                for point in q['key_points']:
                    point_words = point.lower().split()
                    # Check if key concepts are mentioned
                    if any(word in response_lower for word in point_words if len(word) > 3):
                        points_covered += 1
                        feedback.append(f"✅ Covered: {point}")
                    else:
                        feedback.append(f"❌ Missing: {point}")
                
                # Score based on coverage (simplified)
                question_score = min(int((points_covered / len(q['key_points'])) * q['marks']), q['marks'])
                
                if question_score >= q['marks'] * 0.8:
                    st.success(f"Excellent response! ({question_score}/{q['marks']} marks)")
                elif question_score >= q['marks'] * 0.6:
                    st.info(f"Good response with room for improvement ({question_score}/{q['marks']} marks)")
                else:
                    st.warning(f"Response needs significant improvement ({question_score}/{q['marks']} marks)")
                
                for fb in feedback:
                    if "✅" in fb:
                        st.success(fb)
                    else:
                        st.error(fb)
                
                written_score += question_score
                
            else:
                st.error("No response provided (0 marks)")
            
            # Show sample answer
            with st.expander(f"Sample Answer for C{i+1}"):
                st.info(q['sample'])
                st.markdown("**Key points to include:**")
                for point in q['key_points']:
                    st.write(f"• {point}")
            
            st.markdown("---")
        
        total_marks += written_score
        st.info(f"**Section C Total: {written_score}/15 marks**")
        
        # Final Results
        percentage = (total_marks / max_marks) * 100
        
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 2rem; border-radius: 15px; text-align: center; margin: 2rem 0;">
        <h2>🎓 Final Assessment Results</h2>
        <h3>Total Score: {total_marks}/{max_marks} marks ({percentage:.1f}%)</h3>
        </div>
        """, unsafe_allow_html=True)
        
        # Grade boundaries and feedback
        if percentage >= 85:
            grade = "A*"
            feedback = "🌟 Outstanding! Excellent understanding of forces and motion concepts."
        elif percentage >= 75:
            grade = "A"
            feedback = "⭐ Excellent work! Strong grasp of physics principles."
        elif percentage >= 65:
            grade = "B"
            feedback = "👍 Good performance! Solid understanding with minor gaps."
        elif percentage >= 55:
            grade = "C"
            feedback = "✅ Satisfactory. You understand the basics but need to work on applications."
        elif percentage >= 45:
            grade = "D"
            feedback = "📚 Below expectations. Review key concepts and practice more problems."
        else:
            grade = "F"
            feedback = "📖 Significant gaps in understanding. Seek additional help and review all sections."
        
        st.markdown(f"""
        <div style="background-color: {'#4CAF50' if percentage >= 65 else '#FF9800' if percentage >= 45 else '#F44336'}; color: white; padding: 1.5rem; border-radius: 10px; margin: 1rem 0;">
        <h3>Grade: {grade}</h3>
        <p>{feedback}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Improvement suggestions
        st.markdown("### 📈 Areas for Improvement")
        
        if mc_score < 8:
            st.warning("🔍 **Conceptual Understanding**: Review basic force concepts and Newton's laws")
        if calc_score < 12:
            st.warning("🧮 **Problem Solving**: Practice more calculation problems and show clear working")
        if written_score < 12:
            st.warning("✍️ **Communication**: Work on explaining physics concepts clearly using scientific terminology")
        
        # Reset button
        if st.button("🔄 Retake Assessment"):
            st.session_state.assessment_started = False
            st.session_state.assessment_answers = {}
            st.session_state.assessment_submitted = False
            st.rerun()import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyArrowPatch
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
import time
import random

# Page configuration
st.set_page_config(
    page_title="Forces and Motion Lab",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.8rem;
        color: #2e8b57;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .concept-box {
        background-color: #f0f8ff;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin: 1rem 0;
    }
    .example-box {
        background-color: #f5f5dc;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #ffa500;
        margin: 1rem 0;
    }
    .law-box {
        background-color: #e6f3ff;
        padding: 1.5rem;
        border-radius: 10px;
        border: 2px solid #4169e1;
        margin: 1rem 0;
    }
    .quiz-correct {
        color: #28a745;
        font-weight: bold;
    }
    .quiz-incorrect {
        color: #dc3545;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.markdown('<h1 class="main-header">🚀 Forces and Motion Learning Lab</h1>', unsafe_allow_html=True)
    st.markdown("**NGSS Grade 8 Physics - Forces and Interactions**")
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a section:", [
        "🏠 Home",
        "📚 Concept Review",
        "⚖️ Newton's Laws",
        "📊 Force Diagrams", 
        "🧪 Interactive Simulations",
        "❓ Practice Questions",
        "🎯 Assessment Quiz"
    ])
    
    if page == "🏠 Home":
        show_home()
    elif page == "📚 Concept Review":
        show_concepts()
    elif page == "⚖️ Newton's Laws":
        show_newtons_laws()
    elif page == "📊 Force Diagrams":
        show_force_diagrams()
    elif page == "🧪 Interactive Simulations":
        show_simulations()
    elif page == "❓ Practice Questions":
        show_practice_questions()
    elif page == "🎯 Assessment Quiz":
        show_quiz()

def show_home():
    st.markdown("""
    ## Welcome to the Forces and Motion Learning Lab! 🔬
    
    This interactive platform will help you understand the fundamental concepts of forces and motion 
    that govern our everyday world. You'll explore Newton's three laws of motion, learn to create 
    and interpret force diagrams, and see these concepts in action through simulations.
    
    ### What You'll Learn:
    - **Forces**: What they are and how they affect motion
    - **Newton's Three Laws of Motion**: The fundamental rules governing how objects move
    - **Force Diagrams**: Visual representations of forces acting on objects
    - **Net Force**: How multiple forces combine to affect motion
    - **Balanced vs. Unbalanced Forces**: The key to understanding motion
    
    ### NGSS Alignment:
    This content aligns with **MS-PS2-2**: Plan an investigation to provide evidence that the change 
    in an object's motion depends on the sum of forces on the object and the mass of the object.
    """)
    
    # Quick concept preview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="concept-box">
        <h4>🎯 Forces</h4>
        <p>A force is a push or pull that can change an object's motion. Forces have both magnitude (strength) and direction.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="concept-box">
        <h4>⚡ Motion</h4>
        <p>Motion is the change in position of an object over time. An object's motion depends on the forces acting on it.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="concept-box">
        <h4>⚖️ Balance</h4>
        <p>When forces are balanced, there's no change in motion. When unbalanced, objects accelerate.</p>
        </div>
        """, unsafe_allow_html=True)

def show_concepts():
    st.markdown('<h2 class="section-header">📚 Fundamental Concepts</h2>', unsafe_allow_html=True)
    
    # What is a Force?
    st.markdown("""
    <div class="concept-box">
    <h3>What is a Force? 🤔</h3>
    <p>A <strong>force</strong> is simply a push or a pull. Every time you:</p>
    <ul>
        <li>Push a door open</li>
        <li>Pull a rope</li>
        <li>Kick a soccer ball</li>
        <li>Sit in a chair</li>
    </ul>
    <p>You are applying a force!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Force Characteristics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="example-box">
        <h4>🎯 Force has MAGNITUDE</h4>
        <p><strong>Magnitude</strong> = How strong the force is</p>
        <ul>
            <li>A gentle push vs. a hard push</li>
            <li>Measured in Newtons (N)</li>
            <li>1 Newton ≈ force needed to lift an apple</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="example-box">
        <h4>🧭 Force has DIRECTION</h4>
        <p><strong>Direction</strong> = Which way the force points</p>
        <ul>
            <li>Up, down, left, right</li>
            <li>North, south, east, west</li>
            <li>Forward, backward</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Types of Forces
    st.markdown("### Common Types of Forces")
    
    force_data = {
        'Force Type': ['Gravitational', 'Normal', 'Friction', 'Applied', 'Tension', 'Air Resistance'],
        'Description': [
            'Pull toward Earth (weight)',
            'Support force from surfaces', 
            'Resistance to sliding motion',
            'Force you apply by pushing/pulling',
            'Force transmitted through strings/ropes',
            'Resistance from air molecules'
        ],
        'Example': [
            'Apple falling from tree',
            'Book resting on table',
            'Sliding box slows down',
            'Pushing a shopping cart', 
            'Pulling a wagon with rope',
            'Parachute slowing descent'
        ]
    }
    
    df = pd.DataFrame(force_data)
    st.dataframe(df, use_container_width=True)
    
    # Net Force Concept
    st.markdown("""
    <div class="concept-box">
    <h3>🎯 Net Force - The Key Concept!</h3>
    <p><strong>Net Force</strong> = The overall effect of all forces acting on an object</p>
    <ul>
        <li><strong>Balanced Forces</strong>: Net force = 0 N → No change in motion</li>
        <li><strong>Unbalanced Forces</strong>: Net force ≠ 0 N → Change in motion (acceleration)</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive Net Force Calculator
    st.markdown("### 🧮 Net Force Calculator")
    
    col1, col2 = st.columns(2)
    with col1:
        st.write("**Forces to the RIGHT (+)**")
        force1 = st.slider("Force 1 (N)", 0, 50, 20, key="right1")
        force2 = st.slider("Force 2 (N)", 0, 50, 15, key="right2")
        total_right = force1 + force2
        st.write(f"Total Right Force: {total_right} N")
    
    with col2:
        st.write("**Forces to the LEFT (-)**")
        force3 = st.slider("Force 3 (N)", 0, 50, 10, key="left1")
        force4 = st.slider("Force 4 (N)", 0, 50, 25, key="left2")
        total_left = force3 + force4
        st.write(f"Total Left Force: {total_left} N")
    
    net_force = total_right - total_left
    
    if net_force > 0:
        direction = "RIGHT"
        color = "green"
    elif net_force < 0:
        direction = "LEFT" 
        color = "red"
    else:
        direction = "BALANCED"
        color = "blue"
    
    st.markdown(f"""
    <div style="background-color: {color}; color: white; padding: 1rem; border-radius: 10px; text-align: center;">
    <h3>Net Force = {abs(net_force)} N {direction}</h3>
    <p>{'Object will accelerate!' if net_force != 0 else 'Object stays at rest or constant speed!'}</p>
    </div>
    """, unsafe_allow_html=True)

def show_newtons_laws():
    st.markdown('<h2 class="section-header">⚖️ Newton\'s Three Laws of Motion</h2>', unsafe_allow_html=True)
    
    # Law Selection
    law_choice = st.selectbox("Choose a law to explore:", [
        "First Law - Law of Inertia",
        "Second Law - F = ma", 
        "Third Law - Action-Reaction"
    ])
    
    if law_choice == "First Law - Law of Inertia":
        show_first_law()
    elif law_choice == "Second Law - F = ma":
        show_second_law()
    elif law_choice == "Third Law - Action-Reaction":
        show_third_law()

def show_first_law():
    st.markdown("""
    <div class="law-box">
    <h3>🛑 Newton's First Law - The Law of Inertia</h3>
    <p><strong>"An object at rest stays at rest, and an object in motion stays in motion at constant velocity, unless acted upon by an unbalanced force."</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Concept Explanation
    st.markdown("""
    <div class="concept-box">
    <h4>What does this mean? 🤔</h4>
    <ul>
        <li><strong>Objects resist changes in motion</strong> - this resistance is called INERTIA</li>
        <li><strong>If something isn't moving</strong> → it wants to keep not moving</li>
        <li><strong>If something is moving</strong> → it wants to keep moving in the same direction at the same speed</li>
        <li><strong>Only unbalanced forces can change motion!</strong></li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Real-world examples
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="example-box">
        <h4>🚗 Car Example</h4>
        <p><strong>Scenario:</strong> You're in a car that suddenly stops</p>
        <p><strong>What happens:</strong> Your body keeps moving forward!</p>
        <p><strong>Why:</strong> Your body has inertia - it resists the change in motion. That's why we wear seatbelts!</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="example-box">
        <h4>📚 Book on Table</h4>
        <p><strong>Scenario:</strong> A book sitting on a table</p>
        <p><strong>What happens:</strong> It stays there until you push it</p>
        <p><strong>Why:</strong> The book has inertia. Forces are balanced (gravity down, normal force up), so no motion change.</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Interactive demonstration
    st.markdown("### 🎮 Interactive Inertia Demo")
    
    if st.button("🚗 Start/Stop Car Demo"):
        st.markdown("""
        **Imagine you're in a car...**
        
        🚗💨 Car accelerating forward → You feel pushed back into your seat
        - Your body resists the forward acceleration (inertia!)
        
        🚗🛑 Car suddenly brakes → You lurch forward  
        - Your body wants to keep moving forward (inertia!)
        
        🚗↩️ Car turns right → You slide left
        - Your body wants to keep going straight (inertia!)
        """)
    
    # Force analysis
    st.markdown("### Force Analysis for First Law")
    
    # Create a simple visualization
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Balanced forces (no motion change)
    ax1.set_xlim(-3, 3)
    ax1.set_ylim(-2, 2)
    ax1.add_patch(plt.Rectangle((-0.5, -0.5), 1, 1, color='blue', alpha=0.7))
    ax1.arrow(-2, 0, 1.5, 0, head_width=0.2, head_length=0.2, fc='red', ec='red')
    ax1.arrow(2, 0, -1.5, 0, head_width=0.2, head_length=0.2, fc='red', ec='red')
    ax1.text(-2, 0.5, '10N', fontsize=12, ha='center')
    ax1.text(2, 0.5, '10N', fontsize=12, ha='center')
    ax1.set_title('Balanced Forces\nNet Force = 0N\nNo Change in Motion')
    ax1.grid(True, alpha=0.3)
    ax1.set_aspect('equal')
    
    # Unbalanced forces (motion change)
    ax2.set_xlim(-3, 3)
    ax2.set_ylim(-2, 2)
    ax2.add_patch(plt.Rectangle((-0.5, -0.5), 1, 1, color='blue', alpha=0.7))
    ax2.arrow(-2, 0, 1.5, 0, head_width=0.2, head_length=0.2, fc='red', ec='red')
    ax2.arrow(2, 0, -1, 0, head_width=0.2, head_length=0.2, fc='red', ec='red')
    ax2.text(-2, 0.5, '15N', fontsize=12, ha='center')
    ax2.text(2, 0.5, '10N', fontsize=12, ha='center')
    ax2.set_title('Unbalanced Forces\nNet Force = 5N →\nObject Accelerates →')
    ax2.grid(True, alpha=0.3)
    ax2.set_aspect('equal')
    
    st.pyplot(fig)

def show_second_law():
    st.markdown("""
    <div class="law-box">
    <h3>⚡ Newton's Second Law - The Acceleration Law</h3>
    <p><strong>"The acceleration of an object is directly proportional to the net force acting on it and inversely proportional to its mass."</strong></p>
    <h4 style="text-align: center; color: red;">F = ma</h4>
    </div>
    """, unsafe_allow_html=True)
    
    # Concept breakdown
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="concept-box">
        <h4>F = Force</h4>
        <ul>
            <li>Measured in Newtons (N)</li>
            <li>The NET FORCE</li>
            <li>Sum of all forces</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="concept-box">
        <h4>m = Mass</h4>
        <ul>
            <li>Measured in kilograms (kg)</li>
            <li>Amount of matter</li>
            <li>Resistance to acceleration</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="concept-box">
        <h4>a = Acceleration</h4>
        <ul>
            <li>Measured in m/s²</li>
            <li>Change in velocity</li>
            <li>Speeding up or slowing down</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # What the equation tells us
    st.markdown("""
    <div class="example-box">
    <h4>🧠 What F = ma Tells Us:</h4>
    <ul>
        <li><strong>More force = More acceleration</strong> (if mass stays the same)</li>
        <li><strong>More mass = Less acceleration</strong> (if force stays the same)</li>
        <li><strong>No net force = No acceleration</strong> (F = 0, so a = 0)</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive calculator
    st.markdown("### 🧮 F = ma Calculator")
    
    calc_type = st.radio("What do you want to calculate?", 
                        ["Force (F)", "Mass (m)", "Acceleration (a)"])
    
    if calc_type == "Force (F)":
        mass = st.number_input("Mass (kg):", min_value=0.1, value=10.0, step=0.1)
        acceleration = st.number_input("Acceleration (m/s²):", value=2.0, step=0.1)
        force = mass * acceleration
        st.success(f"**Force = {force:.1f} N**")
        
    elif calc_type == "Mass (m)":
        force = st.number_input("Force (N):", min_value=0.1, value=20.0, step=0.1)
        acceleration = st.number_input("Acceleration (m/s²):", min_value=0.1, value=2.0, step=0.1)
        mass = force / acceleration
        st.success(f"**Mass = {mass:.1f} kg**")
        
    else:  # Acceleration
        force = st.number_input("Force (N):", value=20.0, step=0.1)
        mass = st.number_input("Mass (kg):", min_value=0.1, value=10.0, step=0.1)
        acceleration = force / mass
        st.success(f"**Acceleration = {acceleration:.1f} m/s²**")
    
    # Real-world examples
    st.markdown("### 🌍 Real-World Examples")
    
    examples = [
        {
            "title": "🚗 Car Acceleration",
            "description": "A 1000 kg car accelerates at 3 m/s²",
            "calculation": "F = ma = 1000 kg × 3 m/s² = 3000 N",
            "insight": "The engine must provide 3000 N of force!"
        },
        {
            "title": "🏃 Running Person", 
            "description": "A 50 kg person accelerates at 2 m/s²",
            "calculation": "F = ma = 50 kg × 2 m/s² = 100 N",
            "insight": "The person pushes backward on ground with 100 N of force!"
        },
        {
            "title": "📱 Dropping Phone",
            "description": "A 0.2 kg phone falls with gravity (9.8 m/s²)",
            "calculation": "F = ma = 0.2 kg × 9.8 m/s² = 1.96 N",
            "insight": "Gravity pulls the phone down with about 2 N of force!"
        }
    ]
    
    for i, example in enumerate(examples):
        with st.expander(example["title"]):
            st.write(f"**Scenario:** {example['description']}")
            st.write(f"**Calculation:** {example['calculation']}")
            st.write(f"**Key Insight:** {example['insight']}")

def show_third_law():
    st.markdown("""
    <div class="law-box">
    <h3>🔄 Newton's Third Law - Action-Reaction Law</h3>
    <p><strong>"For every action, there is an equal and opposite reaction."</strong></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Concept explanation
    st.markdown("""
    <div class="concept-box">
    <h4>What does this mean? 🤔</h4>
    <ul>
        <li><strong>Forces always come in pairs</strong></li>
        <li><strong>When you push on something, it pushes back on you</strong></li>
        <li><strong>The forces are equal in strength but opposite in direction</strong></li>
        <li><strong>The forces act on different objects</strong></li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive examples
    st.markdown("### 🎮 Interactive Examples")
    
    example_choice = st.selectbox("Choose an example:", [
        "🚶 Walking",
        "🚀 Rocket Launch", 
        "🏊 Swimming",
        "🪑 Sitting in Chair",
        "🏈 Catching Ball"
    ])
    
    if example_choice == "🚶 Walking":
        st.markdown("""
        <div class="example-box">
        <h4>🚶 Walking Example</h4>
        <p><strong>Action:</strong> You push backward on the ground with your foot</p>
        <p><strong>Reaction:</strong> The ground pushes forward on your foot</p>
        <p><strong>Result:</strong> You move forward!</p>
        <p><strong>Think about it:</strong> Try walking on ice - less friction means the ground can't push back as hard!</p>
        </div>
        """, unsafe_allow_html=True)
        
    elif example_choice == "🚀 Rocket Launch":
        st.markdown("""
        <div class="example-box">
        <h4>🚀 Rocket Launch Example</h4>
        <p><strong>Action:</strong> Rocket pushes hot gases downward</p>
        <p><strong>Reaction:</strong> Hot gases push the rocket upward</p>
        <p><strong>Result:</strong> Rocket accelerates upward!</p>
        <p><strong>Cool fact:</strong> This works in space too - no air needed!</p>
        </div>
        """, unsafe_allow_html=True)
        
    elif example_choice == "🏊 Swimming":
        st.markdown("""
        <div class="example-box">
        <h4>🏊 Swimming Example</h4>
        <p><strong>Action:</strong> Swimmer pushes water backward with hands/feet</p>
        <p><strong>Reaction:</strong> Water pushes swimmer forward</p>
        <p><strong>Result:</strong> Swimmer moves through water!</p>
        <p><strong>Think about it:</strong> The harder you push the water back, the faster you go forward!</p>
        </div>
        """, unsafe_allow_html=True)
        
    elif example_choice == "🪑 Sitting in Chair":
        st.markdown("""
        <div class="example-box">
        <h4>🪑 Sitting in Chair Example</h4>
        <p><strong>Action:</strong> Your weight pushes down on the chair</p>
        <p><strong>Reaction:</strong> Chair pushes up on you with equal force</p>
        <p><strong>Result:</strong> You stay in equilibrium (not falling!)</p>
        <p><strong>What if:</strong> If the chair breaks, it can no longer provide the reaction force!</p>
        </div>
        """, unsafe_allow_html=True)
        
    else:  # Catching ball
        st.markdown("""
        <div class="example-box">
        <h4>🏈 Catching Ball Example</h4>
        <p><strong>Action:</strong> Your hands push on the ball to stop it</p>
        <p><strong>Reaction:</strong> Ball pushes back on your hands</p>
        <p><strong>Result:</strong> Ball stops, your hands feel the force!</p>
        <p><strong>Experience it:</strong> Catch a heavy ball vs. light ball - feel the difference in reaction force!</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Common misconceptions
    st.markdown("""
    <div style="background-color: #ffe4e1; padding: 1rem; border-radius: 8px; border-left: 4px solid #ff6b6b;">
    <h4>❌ Common Misconceptions</h4>
    <ul>
        <li><strong>Wrong:</strong> "The reaction force cancels out the action force"</li>
        <li><strong>Right:</strong> They act on different objects, so they don't cancel each other out!</li>
        <br>
        <li><strong>Wrong:</strong> "Heavier objects exert more force"</li>
        <li><strong>Right:</strong> The force depends on the interaction, not just the weight!</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

def show_force_diagrams():
    st.markdown('<h2 class="section-header">📊 Force Diagrams (Free Body Diagrams)</h2>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="concept-box">
    <h3>What is a Force Diagram? 🎯</h3>
    <p>A <strong>force diagram</strong> (also called a free body diagram) is a picture that shows:</p>
    <ul>
        <li><strong>The object</strong> (usually drawn as a simple shape)</li>
        <li><strong>All forces acting on the object</strong> (drawn as arrows)</li>
        <li><strong>The direction and relative size</strong> of each force</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Step-by-step guide
    st.markdown("### 📝 How to Draw Force Diagrams")
    
    step = st.selectbox("Select a step:", [
        "Step 1: Draw the object",
        "Step 2: Identify all forces", 
        "Step 3: Draw force arrows",
        "Step 4: Label each force",
        "Step 5: Check your work"
    ])
    
    if step == "Step 1: Draw the object":
        st.markdown("""
        <div class="example-box">
        <h4>Step 1: Draw the Object 📦</h4>
        <ul>
            <li>Draw the object as a simple shape (box, circle, dot)</li>
            <li>Keep it simple - details don't matter!</li>
            <li>Place it in the center of your diagram</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    elif step == "Step 2: Identify all forces":
        st.markdown("""
        <div class="example-box">
        <h4>Step 2: Identify ALL Forces 🔍</h4>
        <p>Ask yourself: "What is touching or pulling on this object?"</p>
        <ul>
            <li><strong>Gravity:</strong> Always pulls down (weight)</li>
            <li><strong>Normal force:</strong> From surfaces the object touches</li>
            <li><strong>Friction:</strong> Opposes motion along surfaces</li>
            <li><strong>Applied forces:</strong> Pushes, pulls, etc.</li>
            <li><strong>Tension:</strong> From ropes, strings, cables</li>
            <li><strong>Air resistance:</strong> Opposes motion through air</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    elif step == "Step 3: Draw force arrows":
        st.markdown("""
        <div class="example-box">
        <h4>Step 3: Draw Force Arrows ➡️</h4>
        <ul>
            <li><strong>Start arrows FROM the object</strong></li>
            <li><strong>Point arrows in the direction the force acts</strong></li>
            <li><strong>Make arrow length proportional to force size</strong></li>
            <li><strong>Use straight lines with clear arrowheads</strong></li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
    elif step == "Step 4: Label each force":
        st.markdown("""
        <div class="example-box">
        <h4>Step 4: Label Each Force 🏷️</h4>
        <ul>