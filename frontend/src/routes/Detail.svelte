<script>
    import fastapi from "../lib/api"
    import Error from "../components/Error.svelte"
    import { push } from "svelte-spa-router"
    import { is_login } from "../lib/store"
    import moment from 'moment/min/moment-with-locales' 
    moment.locale('ko')    

    export let params = {}
    //Detail 컴포넌트를 호출할때 전달한 파라미터 값을 읽으려면 다음과 같이 params 변수를 선언
    let question_id = params.question_id
    let question = {answers:[]} 
    let content = ""
    let error = {detail:[]}

    function get_question() {
        fastapi("get", "/api/question/detail/" + question_id, {}, (json) => { 
            question = json
        }) 
    }
    get_question()

    function post_answer(event) { 
        event.preventDefault()
        let url = "/api/answer/create/" + question_id 
        let params = {
            content: content 
        }
        fastapi('post', url, params, 
            (json) => {
                content = '' 
                error = {detail:[]} 
                get_question()
            }, 
            (err_json) => {
                error = err_json
            }
        )
    }
</script>

<div class="container my-3"> 
    <!-- 질 문 -->
    <h2 class="border-bottom py-2">{question.subject}</h2> 
    <div class="card my-3">
        <div class="card-body">
            <div class="card-text" style="white-space: pre-line;">{question.content}</div>
            <div class="d-flex justify-content-end">
                <div class="badge bg-light text-dark p-2  text-start"> 
                    <div class="mb-2">{ question.user ? question.user.username : ""}</div> 
                    <div>{moment(question.create_date).format("YYYY년 MM월 DD일 hh:mm a")}</div>
                </div> 
            </div>
        </div>
    </div>
    <button class="btn btn-secondary" on:click="{() => { 
        push('/')
    }}">목록으로</button>

    <!-- 답 변 목 록 -->
    <h5 class="border-bottom my-3 py-2">{question.answers.length}개의 답변이 있습니다.</h5>
    {#each question.answers as answer} 
    <div class="card my-3">
        <div class="card-body">
            <div class="card-text" style="white-space: pre-line;">{answer.content}</div>
            <div class="d-flex justify-content-end">
                <div class="badge bg-light text-dark p-2 text-start"> 
                    <div class="mb-2">{ answer.user ? answer.user.username : ""}</div>
                    <div>{moment(answer.create_date).format("YYYY년 MM월 DD일 hh:mm a")}</div>
                </div> 
            </div>
        </div> 
    </div> 
    {/each}
    <!-- 답 변 등 록 -->
    <Error error={error} />
    <form method="post" class="my-3"> 
        <div class="mb-3">
            <textarea rows="10" bind:value={content} disabled={$is_login ? "" : "disabled"} class="form-control"></textarea> 
        </div>
        <input type="submit" value="답변 등록" class="btn btn-primary {$is_login ? '' : 'disabled'}" on:click="{post_answer}" />
    </form>
</div>