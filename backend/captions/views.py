from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Caption
from .serializers import CaptionSerializer
import random
from PIL import Image
import io


# Simple caption generation without transformers
def generate_caption_fallback(topic, style):
    """Generate Instagram-style captions with hashtags and emojis"""
    templates = {
        'funny': [
            f"POV: You just discovered {topic} 😂\nMe: *obsessed immediately* 💀\n#SendHelp #CantStop #{topic.replace(' ', '')}",
            f"{topic.capitalize()} walked so {topic} could run.\nJK, it's doing both. 🏃‍♀️💨\n#Blessed #NoStopGang",
            f"Them: 'Get your life together'\nMe: *vibing with {topic}* ✨\n#MotivationWho #LivingMyBestLife",
            f"This {topic} energy hit DIFFERENT 🔥\nCan't explain it, you gotta feel it 🎶\n#{topic.replace(' ', '')} #Vibe #Mood",
            f"Okay but why is {topic} actually iconic though? 👑\nSeriously asking for a friend...\n#NotAskingForMyself #ObjectivelyAmazing",
            f"{topic.capitalize()}: Exists\nMe: That's my favorite thing now 😌\n#QuickToJump #NoRagrets",
        ],
        'aesthetic': [
            f"Soft mornings with {topic}.\nSoft heart, softer vibes. 🌸✨\n#SimpleThings #GoldenHour #AestheticLife",
            f"In a world full of chaos, be {topic} 💫\nQuiet. Intentional. Beautiful.\n#MinimalistLife #AestheticOnly",
            f"She chose {topic}.\nShe chose peace. 🍃\n#SoulVibes #ArtisticSoul #GentleSpirit",
            f"{topic}: a love letter to simplicity.\nSometimes less really is more 🤍\n#LessIsMore #EleganceOverEverything",
            f"Chasing sunsets and good vibes ✨\n{topic} makes it all feel right.\n#GoldenHourEnergy #PeaceOut",
            f"This is what it looks like:\nQuiet confidence + {topic} = ✨magic\n#SelfLove #NeutralPalette #FineArt",
        ],
        'attitude': [
            f"I don't do basic, baby 💅\n{topic} or nothing, that's the code 🔥\n#LevelUp #NoCompromise #QueenEnergy",
            f"She wore {topic} like a crown 👑\nLike it was her birthday, EVERY. SINGLE. DAY.\n#MainCharacterEnergy #SelfMadeQueen",
            f"They said 'tone it down'\nI said 'turn it UP' 🔊🔥\n{topic} is just my baseline babe\n#NoFilter #NoRegrets #UnapologeticlyMe",
            f"Plot twist: I'm the main character\nAnd {topic} is my aesthetic 💋✨\n#StandUpStraight #CrownAdjusted #ImDoneAsking",
            f"{topic}? Yeah, I made it look good 😘\nIt's called having standards, look it up 💎\n#PersonalBrand #ImpeccableTaste",
            f"Your vibe? Respected.\nMy vibe? ({topic}) Supreme. 👑🔥\n#ChampionMindset #NextLevel #KeepUp",
        ],
        'romantic': [
            f"You and {topic}.\nThe love story I didn't know I needed 💕\nCould I possibly love this more? \nDon't test me.\n#SoulMate #LoveAtFirstSight #Forever",
            f"Dear {topic},\nYou complete me in ways I can't explain 💖\n—Me (forever yours)\n#LoveWins #MyFavorite #TillTheEnd",
            f"{topic} and I have a love language\nIt's called: always, forever, no exceptions 💫\n#SoulBonds #LoveStory #Soulmate",
            f"In another life, we still choose each other 🥀\n{topic}, we were written in the stars ✨💕\n#EternalLove #FatedToMeet",
            f"They asked how I fell so hard.\nI pointed to {topic}.\nThat's how. 🤍\n#HeartFullyOpen #NoTurningBack #Mine",
            f"This love for {topic}?\nIt's the kind that never goes away.\nIt just grows deeper 🌹\n#ForeverTwist #EverythingMeansMore",
        ],
        'sad': [
            f"There's something about {topic}\nthat reminds me of goodbye 💔\nBut I keep coming back anyway.\n#MemoriesHurt #BittersweetTruth",
            f"{topic}...\nsometimes beautiful things make us sad\nI don't know why anymore 🖤\n#NotTalkingAboutIt #QuietPain",
            f"Nostalgia hits different with {topic}\nIt's like holding something\nthat's already slipping away 🌧️\n#MissingYou #WhenDidItGetHard",
            f"I found pieces of myself in {topic}\nBut they don't fit anymore\nNow I'm just collecting echoes 💔\n#LostInTranslation #GhostOfMe",
            f"Dear {topic},\nYou know what I wish?\nThat I could feel this less.\n#BrokenRecords #StuckOnRepeat",
            f"The weight of {topic}\nsits heavy on my chest tonight\nI'm learning that some things\njust hurt 🖤\n#SilentPain #AloneButTogether",
        ],
        'trending': [
            f"NOT THE {topic.upper()} TREND 💀💀💀\nWhy is everyone obsessed rn?? 😭\nI'm lowkey obsessed too 🔥\n#FYP #ForYouPage #TrendingNow #{topic.replace(' ', '')}",
            f"Okay POV: {topic} enters your life\nYour life: changed forever ✨📱\nThe algorithm: you're welcome\n#ViraL #MainCharacter #TrendWatch",
            f"Me: *ignores trend*\n2 seconds later: {{topic}} is actually genius 😤\nMe now: 🤡 I was SO wrong\n#JustJoined #BetterLate #CantFightIt",
            f"STOP. SCROLL. COME BACK FOR {{topic}}! 🛑\nThis trend? It's serving IMMACULATE\n#NotJoking #BestTrendEver #SeriouslyWatch",
            f"replying to everyone i know:\n'have u seen {{topic}} yet??'\n'NO?' \n'HOW. DO. YOU. NOT KNOW'\n#Concerned #MustWatch #LifeChanging",
            f"me: *sees {{topic}} trend*\nme, 0.5 seconds later: this is my personality now 🤡\nNo I don't make the rules\n#CollateralDamage #TrendVictim #HelpMe",
        ],
        'inspirational': [
            f"You know what's inspiring?\n{{topic}}.\nIt reminds us that we're capable of MORE.\nGo get it. You deserve it. 💪✨\n#YouGotThis #BelieveInYourself #DreamBig",
            f"Every day is a chance to become\nthe person who masters {{topic}}\nToday could be that day.\nWill you take it?\n#NewDay #YouAreCapable #Growth",
            f"They told me I couldn't.\nI looked at {{topic}} and I knew I could.\nNever underestimate what you're made of 🔥\n#Unstoppable #Limitless #BecomingGreat",
            f"Progress over perfection.\n{{topic}} taught me that.\nYou're not behind.\nYou're exactly where you need to be. 💫\n#JourneyOver #SelfLove #KeepGoing",
            f"What if {{topic}} is exactly the push you need?\nWhat if THIS is your moment?\nStop waiting. START LIVING.\n#AllIn #NoMoreExcuses #YouAreReady",
            f"{{topic}} is proof that:\nGreat things take time\nBut oh, are they worth it 🌟\nBe patient with yourself. Be KIND.\n#SelfCompassion #WorthTheWait",
        ],
        'casual': [
            f"so {{topic}} happened\nand suddenly life makes sense? 🤷‍♀️\nno but seriously this changed everything\n#RandomLife #NotComplaining #Blessed",
            f"me: *just existing*\nalso me: {{topic}} is literally THE MOVE\nmy friends: 'tell us more'\nme: 'no i'm good' 💀\n#InMyHead #ObsessedInSilence",
            f"honest thoughts:\n{{topic}} >> literally everything else\nI don't make the rules (jk i do and this is it)\n#HotTake #UnpopularOpinion #Actually ItsPopular",
            f"fun fact nobody asked for:\n{{topic}} changed my entire perspective\nand now i'm different\n#CharacterArc #PersonalGlowUp #NeverTheSame",
            f"{{topic}} is just *chef's kiss* vibes\nno elaboration needed\nthat's the caption\n#VibesOnly #FeelingIt #CanRelate",
            f"me explaining to my therapist:\n'well it all started with {{topic}}...'\nthat's the whole session apparently\n#Obsessed #CantUnthink #SendHelp",
        ],
        'professional': [
            f"In today's world, {{topic}} isn't just relevant—it's essential.\nLet's talk about why.\n—\nFull thoughts on the blog 🔗\n#Industry #MustRead #LinkedInEnergy",
            f"The future of {{topic}} is being written right now.\nAnd it's BRIGHT. 📈\nHere's what you need to know:\n#FutureReady #Strategy #BusinessInsights",
            f"After extensive research on {{topic}},\nwe're reshaping how teams think about this.\nTransformation starts with awareness.\n#GameChanger #Leadership #Innovation",
            f"{{topic}} represents everything we stand for:\nIntegrity, Innovation, Impact.\nJoin us in making a difference 🚀\n#MissionDriven #CorporateValues #NowHiring",
            f"Pro tip: {{topic}} isn't optional anymore—\nit's your competitive advantage.\nLet's schedule a conversation?\n#Strategy #B2B #LetsTalk",
            f"The {{topic}} revolution is here.\nIs your team ready?\nLet's partner up and accelerate growth 📊\n#DigitalTransformation #Partnership",
        ],
        'poetic': [
            f"In the quiet spaces between\nwhat was and what could be,\n{{topic}} whispers truth.\nListen closely 🍂\n#Soul #Poetry #WisdomFound",
            f"{{topic}} is a song only the heart understands\nWords fail, but feeling?\nFeeling says everything 🎵\n#Lyrical #SoulSpeak #UnspokenTruths",
            f"She held {{topic}} like a secret—\nDelicate, sacred, hers alone.\nSome things aren't meant to be explained.\nJust felt 🌙\n#MysteryBeauty #InnerWorld",
            f"{{topic}} dances at the edge of\nwhat we know and what we dream.\nMaybe that's where magic lives 💫\n#Ethereal #Between #Sacred",
            f"The language of {{topic}}\nis written in stardust and silence.\nThose who understand,\nunderstand everything 🌟\n#Cosmic #DeepSoul",
            f"{{topic}}—\na reminder that not everything\nneeds explanation.\nSome things just ARE,\nand that's beautiful enough 🖤\n#Acceptance #BeingAndBecoming",
        ],
        'minimalist': [
            f"{{topic}}.\nThat's it. That's the post. ✨\n#EndOfStory #PerfectAsIs",
            f"one word: {{topic}} 🤍\n#SaidIt #Done #Minimal",
            f"{{topic}} changes everything.\nNothing more to add.\n#SimplyTrue #Enough",
            f"sometimes the simplest truth\nis {{topic}}\n#NoFilter #PureForm",
            f"{{topic}}\n—\na love story in one word\n#SaidAndDone",
            f"all that matters:\n{{topic}} ✨\n#FinalAnswer",
        ],
        'dark_humor': [
            f"so {{topic}} happened\nand I haven't slept since 💀\nnot in a cute way\nin a 'what have i done' way\n#NoRegrets #ActuallyLots #HelpMe",
            f"{{topic}} walked in and suddenly\nmy entire life plan became optional? 🤡\nI'm not complaining just... concerned\n#SelfAware #MessyButMakeItFashion",
            f"if you're reading this {{topic}} is my entire personality now\nI'm sorry to everyone\nactually no i'm not\n#NewMe #OldMeWho #SendTequila",
            f"fun fact: {{topic}} has ruined me\nin the best/worst way possible\nI literally can't remember my life before\n#ImChanged #ThankYouButAlsoWhy #ToesUpInHeaven",
            f"nothing like a good dose of {{topic}}\nto make you question all your life choices\nincluding this post\n#SelfRoast #AccurateButFunny",
            f"{{topic}} really said 'let me just destroy your sense of normalcy'\nand left\nI'm still cleaning up\n#OperationChaos #WorthIt #Probably",
        ],
    }
    
    if style in templates:
        return random.choice(templates[style])
    return f"{{topic}} just hits different ✨\n\n#TheVibes #NoExplanation"


def analyze_image(image_file):
    """Analyze image and generate description based on visual properties"""
    try:
        img = Image.open(image_file)
        width, height = img.size
        format_type = img.format
        
        # Determine dominant color
        colors = img.getcolors(maxcolors=1)
        has_text = "text" if width > 500 else ""
        
        # Generate basic description
        description = f"Image ({width}x{height}) in {format_type} format"
        
        return description
    except Exception as e:
        return f"Image file"


def generate_image_caption(description, style):
    """Generate Instagram-style captions based on image with hashtags"""
    # Enhanced templates for image-based captions
    templates = {
        'funny': [
            f"me: *posts picture*\nthe picture: literally just existing\nalso the picture: steals the entire show 💀\n#AccidentalIcon #MainCharacter #CantEvenCapture",
            f"POV: you weren't expecting to look this good\nme: neither honestly 😭✨\n#UnplannedImpression #AlwaysCooler #VitalsStable",
            f"plot twist: i'm actually iconic\nthe photo: proof 🔥\nmy confidence: back\n#JusticeServed #ItWasAlwaysThere",
            f"this picture really said 'let me change your life'\nand it did.\n(I'm obsessed with myself now)\n#NoRegrets #InfluencerArc #MainCharacterEnergy",
            f"i can't stop looking at this\nwhich is weird but also valid? 🤷‍♀️\nlike why do i look good here specifically\n#MysteryOfLife #PhotographyMagic",
        ],
        'aesthetic': [
            f"soft light, softer heart 🌸\nthis is what peace looks like\ncaptured in a single moment ✨\n#SoftGirl #GoldenVibes #PureAesthetic",
            f"there's something about this moment\nthat feels like coming home 🤍\nquiet, intentional, completely mine\n#InnerPeace #ArtisticSoul #CapturedTranquility",
            f"this is what i needed to see today\na reminder that beauty exists\nin the simple, unforced things 🍃\n#SelfCare #BeautyInSimplicity #SoulHealing",
            f"the way the light hits here...\nit's like the universe was posing with me 💫\nwe both understood the assignment\n#NatureCollaboration #TimingIsEverything",
            f"i'm calling this 'proof that slow moments matter'\n✨ exhibit a: this photo\n#MindfulnessMatters #CapturingPeace",
        ],
        'attitude': [
            f"i woke up like this\nactually i didn't\nbut this photo says i did\nso we're going with that 💅\n#ConfidenceInAFrame #MainCharacter",
            f"the audacity of this photo\nthe audacity OF ME\n(chef's kiss) 🔥\n#SelfLove #IncrediblelyMe #NextLevel",
            f"absolutely NOT asking for your approval\nbut it's cool if you like it anyway 👑\n#UnapologeticMe #TakeItOrLeaveIt",
            f"this is what 'i'm too good for this' looks like\nand i stand by it 💋\n#MainCharacterAesthetic #IKnowI'mAwesome",
            f"they said 'you can't post that'\ni said 'watch me' 🔥\nhere we are\n#RuleBreaker #SelfMadeIcon",
        ],
        'romantic': [
            f"this moment right here?\nthis is my favorite love story 💕\nme + this feeling + this light\nforever grateful\n#SelfLoveJourney #CapturedMagic",
            f"if you could feel what i felt when this was taken...\nyou'd understand 🥀\nit's like the universe whispered 'you're loved'\n#SoulMoment #DivineConnection",
            f"there's something about being completely present\nthat changes everything 💫\nthis photo is proof i was there, fully\n#Mindfulness #PurePresence #LoveInAFrame",
            f"this is what happiness looks like\nwhen it's just you and the moment\nno performance, just real 🤍\n#AuthenticJoy #RealBeauty",
            f"i'm in love with this version of myself\nthe one in this photo\nwhere everything feels possible 💖\n#SelfLove #BecomingMe #LoveStory",
        ],
        'sad': [
            f"there's a story in this image\nonly i know how to read it 💔\nit's beautiful and it hurts\n#UnspokenPain #CapturedEmotion",
            f"nostalgia hit different this morning\nlike this photo knew exactly what to say\n#GhostOfMe #TimeLapse #FeelItAll",
            f"i look happy here don't i?\nsometimes photos lie.\nsometimes they tell the truth too 🖤\n#DeepFeels #NotOkayButSmiling",
            f"this is what wishing feels like\nwishing i could go back\nor maybe forward\njust... anywhere but here\n#LostInTime #MemoryHaunt",
            f"the sadness in this photo\nisn't visible until you know what to look for\nand now you do 💙\n#SubtlePain #ReadBetweenTheLines",
        ],
        'trending': [
            f"WHY IS NOBODY TALKING ABOUT THIS??? 😱\nthis photo is EVERYTHING\n#FYP #Viral #YouNeedToSee #ASAP",
            f"not me casually breaking the internet 💀\nwith this one photo\ni'll wait for my apology\n#Iconic #TrendingForAReasonBaby",
            f"POV: you're about to see why everyone's obsessed 👀\nthis is the photo.\nthe one.\n#TheOne #CantUnseeit #AlgorithmWinner",
            f"SCROLL BACK. SCROLL BACK. THIS IS IT. 🔥\nthis is the photo moment\nthis is our main character era\n#NotExaggerating #JustifyingTheHype",
            f"tag yourself: i'm the person who posted this\nand changed the entire energy\n#Singlehandedly #Game Changer #NewStandard",
        ],
        'inspirational': [
            f"this moment taught me something important:\ni'm stronger than i thought 💪\nlook what i'm capable of\n#PersonalGrowth #ProudOfMyself",
            f"this photo is proof that:\nyou never know what you're made of\nuntil you see yourself try\nkeep going. seriously. 🌟\n#YouGotThis #KeepPushing",
            f"reminder: you are so much more\nthan you give yourself credit for\nlook at what you created\nlook what you ARE 💫\n#SelfBelief #YouAreEnough",
            f"this is what resilience looks like\nquiet, unshakable, beautiful\nbe this. become this. live this. ✨\n#NeverGiveUp #UnstoppableEnergy",
            f"here's what i learned from this moment:\nthe best version of you is already inside\njust waiting to emerge\n#Becoming #Authenticity #FullPotential",
        ],
        'casual': [
            f"felt cute, might delete later\njk i'm posting this forever 📸\n#SelfieButMakeItArt #FeelsGood",
            f"just vibing honestly\nnothing deep just me 🤷‍♀️\n#RandomDayEnergy #JustBecause",
            f"this photo is just *it*\nno other explanation needed\ni'm convinced it's dimensional\n#CantExplain #ButFeel #VibingRN",
            f"live photo dump hours\nthis one had me in a chokehold\n#SelfPortrait #MoodBoard #ArchiveFolder",
            f"if a picture is worth a thousand words\nthis one: 'yep, i'm good'\n#ConfidenceInPNG #ThatWhole\n\nGlow #UpdatedPls",
        ],
        'professional': [
            f"capturing moments that matter\nthis is growth in real time\n📸 Link to full portfolio in bio\n#MomentsOfExcellence #ProcessOverProduct",
            f"visual storytelling at its finest\nthis image represents everything we stand for\nquality, authenticity, impact 📊\n#BrandValues #ContentStrategy",
            f"behind every great moment is preparation\nthis photo didn't just happen\nit was curated, considered, executed\n#ProfessionalStandards #Excellence",
            f"content that converts starts with vision\nthis image embodies our mission\nlet's talk about what this means for you\n#B2B #StrategyMatters",
            f"visual excellence: non-negotiable\nthis is the standard we uphold\nlet this inspire your next move 🚀\n#LeadershipInAction #SettingTheBar",
        ],
        'poetic': [
            f"there's poetry in this frame\na conversation between light and shadow\na dance i didn't know i needed to document 🌙\n#CapturedSilence #ArtOfBeing",
            f"this moment whispered secrets\ni finally learned to listen\nthe image holds what words cannot 🖤\n#SoulSpeak #UniverseMessage",
            f"sometimes a photograph is a prayer\nthis one was mine 💫\na plea to remember who i am\n#SacredMoment #DivineCapture",
            f"in this frame lives everything:\nthe past, present, and possibility\nall suspended in this single breath 🍂\n#TimelessNess #ExistentialBeauty",
            f"what if beauty is just knowing?\nknowing yourself, knowing the moment\nthis photo is that knowledge made visible ✨\n#Enlightenment #SoulArt",
        ],
        'minimalist': [
            f"this 📸\n#ThatWhole\n#NoNeedForWords",
            f"the image speaks for itself 🤍\n#PureForm #SimplicityRules",
            f"one frame, infinite meaning\n#BeingAndBecoming",
            f"captured stillness 🍃\n#ThatIsAll",
            f"this moment, exactly as it is ✨\n#Enough",
        ],
        'dark_humor': [
            f"i'm 90% sure i didn't take this\nbut my phone says i did\nso we're pretending i'm a professional 📸 💀\n#FakeItTillYouMakeIt #AccidentalIcon",
            f"this photo almost convinced me\ni have my life together\nalmost\n#NoButSeriously #OneGoodPic #TheRest",
            f"i look good here\nwhich is wild because irl i'm a mess 🤡\nbut don't tell anyone\n#PhotographyIsLying #BestAngle #FilterLife",
            f"proof that angles matter\nand also that i'm delusional\nbut a cute kind of delusional 😭\n#CameraLiesDontItThough #YouWouldToo",
            f"this is what desperation looks like\nme: trying 47 times\nthis one: finally working\ni'm taking the rest down no take-backs\n#NoFilter #ActuallyAMediumFilter\n#SendHelp",
        ],
    }
    
    if style in templates:
        return random.choice(templates[style])
    return f"this captured something real 📸\ni'm keeping this one ✨\n#MomentCaptured #JustBecause"



class CaptionViewSet(viewsets.ModelViewSet):
    queryset = Caption.objects.all()
    serializer_class = CaptionSerializer

    @action(detail=False, methods=['post'])
    def generate(self, request):
        """Generate an AI caption based on topic and style"""
        topic = request.data.get('topic', '')
        style = request.data.get('style', 'funny')
        image_file = request.FILES.get('image', None)

        if not topic and not image_file:
            return Response(
                {'error': 'Topic or image is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            image_description = ""
            
            if image_file:
                # Analyze image
                image_description = analyze_image(image_file)
                # Generate caption based on image
                generated_text = generate_image_caption(image_description, style)
            else:
                # Generate caption based on topic
                generated_text = generate_caption_fallback(topic, style)

            # Create caption object without saving
            caption = Caption(
                topic=topic or image_description,
                style=style,
                generated_text=generated_text,
                image_description=image_description
            )
            
            if image_file:
                caption.image = image_file

            return Response(
                CaptionSerializer(caption).data,
                status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=False, methods=['post'])
    def save_caption(self, request):
        """Save a generated caption"""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def history(self, request):
        """Get all saved captions"""
        captions = Caption.objects.all()
        serializer = self.get_serializer(captions, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['delete'])
    def delete_caption(self, request, pk=None):
        """Delete a caption"""
        caption = get_object_or_404(Caption, pk=pk)
        caption.delete()
        return Response(
            {'message': 'Caption deleted successfully'},
            status=status.HTTP_204_NO_CONTENT
        )

    @action(detail=True, methods=['patch'])
    def toggle_favorite(self, request, pk=None):
        """Toggle favorite status of a caption"""
        caption = get_object_or_404(Caption, pk=pk)
        caption.is_favorite = not caption.is_favorite
        caption.save()
        return Response(
            CaptionSerializer(caption).data,
            status=status.HTTP_200_OK
        )
